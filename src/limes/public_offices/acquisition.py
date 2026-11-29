"""Bounded, archived roster snapshots with durable explicit-resubmission progress."""

from __future__ import annotations

import hashlib
import json
import time
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from urllib.parse import urlsplit

from limes.archive.store import ArchiveStore
from limes.errors import SourceFetchError, SourceParseError
from limes.geo_scope import NAME as NRW_NAME
from limes.graph.driver import GraphDriver
from limes.public_offices.catalogue import Scope
from limes.public_offices.models import Member, Snapshot
from limes.public_offices.parsing import parse_page
from limes.sources.base import fetch_bytes

MAX_PAGES = 512
MAX_PAGE_BYTES = 5_000_000
MAX_TOTAL_BYTES = 40_000_000
MAX_SECONDS = 1800
AW_PARLIAMENTS = {
    "bt": 5,
    "nw": 4,
}


def _fetch(url: str) -> bytes:
    return fetch_bytes(url, timeout_s=20, max_bytes=MAX_PAGE_BYTES)


class Acquisition:
    """Constructed only by composition. Source-scoped ingestion locks serialize cursors.

    Cached pages are acquisition progress, never coverage. Every resumed snapshot
    is independently re-read before it can be emitted. Only explicit jobs resume;
    a failure never marks a source successful or closes a person's service interval.
    """

    def __init__(
        self, driver: GraphDriver, archive: ArchiveStore, fetch: Callable[[str], bytes] = _fetch
    ) -> None:
        self.driver = driver
        self.archive = archive
        self.fetch = fetch

    def acquire(self, scope: Scope) -> Snapshot:
        started = time.monotonic()
        source = "public_offices_" + scope.code
        rows = self.driver.read(
            "MATCH (s:Source {source_id:$source}) "
            "OPTIONAL MATCH (r:IngestionRun {source_id:$source}) "
            "RETURN s.office_cursor AS cursor, s.last_run_id AS successful_run, "
            "r.run_id AS active_run ORDER BY r.started_at DESC LIMIT 1",
            {"source": source},
            30,
        )
        cursor: dict[str, object] = {}
        if rows and rows[0].get("cursor"):
            cursor = json.loads(str(rows[0]["cursor"]))
            observed = datetime.fromisoformat(str(cursor["observed_at"]))
            success = rows[0].get("successful_run")
            if (success and success == cursor.get("run_id")) or observed < datetime.now(
                UTC
            ) - timedelta(days=1):
                cursor = {}
        if not cursor:
            cursor = {
                "observed_at": datetime.now(UTC).isoformat(),
                "pages": {},
                "run_id": rows[0].get("active_run") if rows else None,
            }
        cache = cursor["pages"]
        if not isinstance(cache, dict):
            raise SourceFetchError("invalid public offices acquisition cursor")
        cursor["run_id"] = rows[0].get("active_run") if rows else None
        self._save(source, cursor)
        total_bytes = 0
        page_reads = 0

        def read(url: str, fresh: bool) -> tuple[bytes, str, str]:
            nonlocal total_bytes, page_reads
            self._allow(scope, url)
            page_reads += 1
            if time.monotonic() - started > MAX_SECONDS or page_reads > MAX_PAGES * 2 + 4:
                raise SourceFetchError("public offices: time/page bound exceeded")
            cached = cache.get(url) if not fresh else None
            digest = cached.get("sha256") if isinstance(cached, dict) else None
            retrieved_at = str(cached.get("retrieved_at")) if isinstance(cached, dict) else ""
            if isinstance(digest, str) and self.archive.exists(digest):
                raw = self.archive.get(digest)
            else:
                raw = self.fetch(url)
                # Archive exact bytes before any parser sees them.
                digest = self.archive.put(source, raw, "application/octet-stream")
                retrieved_at = datetime.now(UTC).isoformat()
                if not fresh:
                    cache[url] = {"sha256": digest, "retrieved_at": retrieved_at}
                    self._save(source, cursor)
            total_bytes += len(raw)
            if len(raw) > MAX_PAGE_BYTES or total_bytes > MAX_TOTAL_BYTES * 2:
                raise SourceFetchError("public offices: byte bound exceeded")
            return raw, str(digest), retrieved_at

        try:
            first = self._collect(scope, read, False, str(cursor["observed_at"]))
            checked = self._collect(scope, read, True, str(cursor["observed_at"]))
            if _signature(first) != _signature(checked):
                # Keep the old raw evidence, discard mixed-time cached progress.
                self._save(source, {"observed_at": cursor["observed_at"], "pages": {}})
                raise SourceFetchError(
                    "public offices: roster changed during acquisition; resubmit"
                )
            checked.consistent = True
            self.driver.write_batch(
                [
                    (
                        "MATCH (s:Source {source_id:$source}) SET s.office_failure=null",
                        {"source": source},
                    )
                ]
            )
            return checked
        except (SourceFetchError, SourceParseError, ValueError, KeyError, TypeError) as exc:
            self.driver.write_batch(
                [
                    (
                        "MATCH (s:Source {source_id:$source}) SET s.office_failure=$failure, "
                        "s.office_failed_at=$at",
                        {"source": source, "failure": str(exc)[:1000], "at": datetime.now(UTC)},
                    )
                ]
            )
            if isinstance(exc, (ValueError, KeyError, TypeError)):
                raise SourceParseError(f"Malformed roster metadata: {exc}") from exc
            raise

    def _save(self, source: str, cursor: dict[str, object]) -> None:
        self.driver.write_batch(
            [
                (
                    "MATCH (s:Source {source_id:$source}) SET s.office_cursor=$cursor",
                    {"source": source, "cursor": json.dumps(cursor, sort_keys=True)},
                )
            ]
        )

    @staticmethod
    def _allow(scope: Scope, url: str) -> None:
        parts = urlsplit(url)
        hosts = {urlsplit(scope.url).hostname, *getattr(scope, "allowed_hosts", ())}
        if scope.kind in ("parliament", "federal_council"):
            hosts.add("www.abgeordnetenwatch.de")
        if (
            parts.scheme != "https"
            or parts.hostname not in hosts
            or parts.username
            or parts.password
            or parts.port not in (None, 443)
        ):
            raise SourceFetchError("public offices: unqualified acquisition URL")

    @staticmethod
    def _collect(
        scope: Scope,
        read: Callable[[str, bool], tuple[bytes, str, str]],
        fresh: bool,
        observed: str,
    ) -> Snapshot:
        if scope.kind == "oparl":
            return Acquisition._collect_oparl(scope, read, fresh, observed)
        if scope.kind in ("council", "sessionnet", "allris"):
            return Acquisition._collect_council(scope, read, fresh, observed)
        if scope.kind in (
            "regional",
            "govt-directory",
            "rp",
            "assembly",
            "lwl-finance",
            "lvr-directory",
            "rvr-directory",
        ):
            return Acquisition._collect_regional(scope, read, fresh, observed)

        todo = [scope.url]
        seen: set[str] = set()
        members: dict[str, Member] = {}
        pages: list[dict[str, str]] = []
        counts: set[int] = set()
        terms: set[str] = set()
        departures: set[str] = set()
        entry_dates: dict[str, datetime] = {}
        source_updates: set[str] = set()
        historical_members: list[Member] = []
        name_aliases: dict[str, list[str]] = {}
        while todo:
            url = todo.pop(0)
            if url in seen:
                continue
            if len(seen) >= MAX_PAGES:
                raise SourceFetchError("public offices: pagination bound exceeded")
            seen.add(url)
            raw, digest, retrieved_at = read(url, fresh)
            pages.append({"url": url, "sha256": digest, "retrieved_at": retrieved_at})
            page = parse_page(scope.code, raw, url)
            if page.source_update_note:
                source_updates.add(page.source_update_note)
            if page.expected_count is not None:
                counts.add(page.expected_count)
            if page.term:
                terms.add(page.term)
            name_aliases.update(page.name_aliases)
            for former in page.historical_members:
                former.evidence_hash = digest
                former.evidence_url = url
                historical_members.append(former)
            departures.update(page.departed_ids)
            entry_dates.update(page.entry_dates)
            for member in page.members:
                member.evidence_hash = digest
                member.evidence_url = url
                prior = members.get(member.external_id)
                if prior is not None:
                    # Alphabet pages may link back to the initial letter. A
                    # conflicting duplicate is never silently selected.
                    old = prior.model_dump(exclude={"evidence_hash", "evidence_url", "locator"})
                    new = member.model_dump(exclude={"evidence_hash", "evidence_url", "locator"})
                    if old != new:
                        raise SourceParseError("conflicting duplicate official person ID")
                members[member.external_id] = member
            todo.extend(u for u in page.next_urls if u not in seen)
        for former in historical_members:
            listed = members.get(former.external_id)
            if listed is not None:
                former.name, former.group = listed.name, listed.group
        for departed in departures:
            ends = [
                m.service_end
                for m in historical_members
                if m.external_id == departed and m.service_end is not None
            ]
            last_exit = max(ends) if ends else None
            reentry = entry_dates.get(departed)
            if last_exit is None or reentry is None or reentry <= last_exit:
                members.pop(departed, None)
        if not members or len(counts) > 1:
            raise SourceParseError("empty roster or inconsistent published serving counts")
        expected = next(iter(counts)) if counts else None
        if expected is not None and expected != len(members):
            raise SourceParseError(
                "published serving count does not reconcile to actual member set"
            )
        term = next(iter(terms)) if len(terms) == 1 else None
        basis = "official_set_and_count" if expected is not None else "official_directory_set"
        if scope.kind == "parliament" and term is None:
            # Qualified secondary term metadata, separately archived. Never
            # confuse an election project with a serving legislative period.
            parliament_url = (
                f"https://www.abgeordnetenwatch.de/api/v2/parliaments/{AW_PARLIAMENTS[scope.code]}"
            )
            raw, digest, retrieved_at = read(parliament_url, fresh)
            pages.append({"url": parliament_url, "sha256": digest, "retrieved_at": retrieved_at})
            project = json.loads(raw)["data"]["current_project"]
            period_id = int(project["id"])
            period_url = f"https://www.abgeordnetenwatch.de/api/v2/parliament-periods/{period_id}"
            raw, digest, retrieved_at = read(period_url, fresh)
            pages.append({"url": period_url, "sha256": digest, "retrieved_at": retrieved_at})
            period = json.loads(raw)["data"]
            as_of = datetime.fromisoformat(observed).date()
            if (
                period["type"] != "legislature"
                or int(period["parliament"]["id"]) != AW_PARLIAMENTS[scope.code]
                or not period.get("start_date_period")
                or datetime.fromisoformat(period["start_date_period"]).date() > as_of
            ):
                raise SourceParseError("secondary current term is unqualified or not yet serving")
            term = f"abgeordnetenwatch:period:{period_id} ({period['label']})"
            basis += ";secondary_term_metadata"
        for member in [*members.values(), *historical_members]:
            member.aliases = name_aliases.get(member.external_id, [])
            member.term = term if scope.kind == "parliament" else None
            if member.service_end is None and member.external_id in entry_dates:
                member.service_start = entry_dates[member.external_id]
                member.service_precision = "day"
            if scope.kind != "parliament":
                from limes.public_offices.profiles import apply_profile

                profile_url = member.profile_url
                raw, digest, retrieved_at = read(profile_url, fresh)
                pages.append({"url": profile_url, "sha256": digest, "retrieved_at": retrieved_at})
                apply_profile(scope.code, member, raw, digest)
        if scope.code == "bt":
            # The departure table is Bundestag-wide and carries no Land. Retain
            # only departures of members the NRW-filtered roster lists (re-entry).
            historical_members = [m for m in historical_members if m.external_id in members]
            for member in members.values():
                member.land = NRW_NAME
            basis += ";official_land_filter"
        if scope.code == "br":
            if {m.role for m in members.values()} != {"regular", "deputy"}:
                raise SourceParseError("Bundesrat member-class coverage is incomplete")
        return Snapshot(
            scope=scope.code,
            observed_at=datetime.fromisoformat(observed),
            members=sorted(members.values(), key=lambda m: m.external_id),
            expected_ids=sorted(members),
            pages=pages,
            term=term,
            expected_count=expected,
            check_basis=basis,
            source_updates=sorted(source_updates),
            historical_members=historical_members,
        )

    @staticmethod
    def _collect_oparl(
        scope: Scope,
        read: Callable[[str, bool], tuple[bytes, str, str]],
        fresh: bool,
        observed: str,
    ) -> Snapshot:
        from typing import Any

        from limes.public_offices.oparl import (
            assemble_oparl_snapshot,
            merge_oparl_objects,
            parse_oparl_page,
        )

        raw, digest, retrieved_at = read(scope.url, fresh)
        pages: list[dict[str, str]] = [
            {"url": scope.url, "sha256": digest, "retrieved_at": retrieved_at}
        ]
        evidence: dict[str, dict[str, str]] = {scope.url: {"url": scope.url, "hash": digest}}
        first_page = parse_oparl_page(raw, scope.url)
        body_candidates = [
            o for o in first_page.objects if str(o.get("type", "")).endswith("/Body")
        ]
        if not body_candidates:
            raise SourceParseError("OParl: qualified Body missing")
        body = body_candidates[0]
        objects: dict[str, dict[str, Any]] = {body["id"]: body}
        merge_oparl_objects(objects, first_page.objects)

        todo_collections: list[str] = []
        for key in (
            "organization",
            "person",
            "membership",
            "legislativeTermList",
            "legislativeTerm",
        ):
            val = body.get(key)
            if isinstance(val, str):
                todo_collections.append(val)
            elif isinstance(val, list):
                todo_collections.extend(u for u in val if isinstance(u, str))

        seen_oparl: set[str] = {scope.url}
        while todo_collections:
            c_url = todo_collections.pop(0)
            if c_url in seen_oparl:
                continue
            if len(seen_oparl) >= MAX_PAGES:
                raise SourceFetchError("public offices: pagination bound exceeded")
            seen_oparl.add(c_url)
            c_raw, c_digest, c_retrieved = read(c_url, fresh)
            pages.append({"url": c_url, "sha256": c_digest, "retrieved_at": c_retrieved})
            evidence[c_url] = {"url": c_url, "hash": c_digest}
            c_page = parse_oparl_page(c_raw, c_url)
            merge_oparl_objects(objects, c_page.objects)
            for next_url in c_page.next_urls:
                if next_url not in seen_oparl:
                    todo_collections.append(next_url)

        org_kinds = dict(getattr(scope, "organization_kinds", ()))
        if not org_kinds:
            councils = [
                o["id"]
                for o in objects.values()
                if str(o.get("type", "")).endswith("/Organization")
                and any(w in str(o.get("name", "")).lower() for w in ("rat", "kreistag"))
            ]
            default_council = councils[0] if councils else None
            for o in objects.values():
                if str(o.get("type", "")).endswith("/Organization"):
                    name = str(o.get("name", "")).lower()
                    if "fraktion" in name or "gruppe" in name:
                        org_kinds[o["id"]] = "group"
                    elif o["id"] == default_council:
                        org_kinds[o["id"]] = "council"
                    elif "ausschuss" in name or "kommission" in name:
                        org_kinds[o["id"]] = "committee"
                    elif "bezirk" in name:
                        org_kinds[o["id"]] = "district"
                    else:
                        org_kinds[o["id"]] = "council"

        term_ids = dict(getattr(scope, "term_ids", ()))
        group_parents = dict(getattr(scope, "group_parents", ()))
        snapshot = assemble_oparl_snapshot(
            scope.code,
            body,
            objects,
            datetime.fromisoformat(observed),
            evidence,
            organization_kinds=org_kinds,
            term_ids=term_ids if term_ids else None,
            group_parents=group_parents if group_parents else None,
        )
        snapshot.pages = pages
        return snapshot

    @staticmethod
    def _collect_council(
        scope: Scope,
        read: Callable[[str, bool], tuple[bytes, str, str]],
        fresh: bool,
        observed: str,
    ) -> Snapshot:
        from limes.public_offices.council_parsing import parse_council_page

        c_format = getattr(scope, "format", None) or (
            "allris" if "allris" in scope.url.lower() or "gr020" in scope.url else "sessionnet"
        )
        raw, digest, retrieved_at = read(scope.url, fresh)
        pages: list[dict[str, str]] = [
            {"url": scope.url, "sha256": digest, "retrieved_at": retrieved_at}
        ]
        obs_dt = datetime.fromisoformat(observed)
        body_id = getattr(scope, "body_id", None) or f"{scope.code}:council"
        body_name = getattr(scope, "body_name", None) or scope.name
        term = getattr(scope, "term", None)
        main_page = parse_council_page(
            c_format, raw, scope.url, obs_dt, body_id=body_id, body_name=body_name, term=term
        )
        members = list(main_page.members)
        historical = list(main_page.historical_members)
        for m in [*members, *historical]:
            m.evidence_hash = digest
            m.evidence_url = scope.url

        term_urls = list(getattr(scope, "term_urls", ()))
        for term_name, t_url in term_urls:
            if t_url == scope.url:
                continue
            t_raw, t_digest, t_retrieved = read(t_url, fresh)
            pages.append({"url": t_url, "sha256": t_digest, "retrieved_at": t_retrieved})
            t_page = parse_council_page(
                c_format,
                t_raw,
                t_url,
                obs_dt,
                body_id=body_id,
                body_name=body_name,
                term=term_name,
            )
            for tm in [*t_page.members, *t_page.historical_members]:
                tm.evidence_hash = t_digest
                tm.evidence_url = t_url
                historical.append(tm)

        expected_ids = sorted(
            m.membership_id or m.external_id for m in members if m.membership_id or m.external_id
        )
        return Snapshot(
            scope=scope.code,
            observed_at=obs_dt,
            members=members,
            historical_members=historical,
            expected_ids=expected_ids,
            expected_count=main_page.expected_count
            if main_page.expected_count is not None
            else len(members),
            pages=pages,
            term=term or main_page.term,
            check_basis="official_council_roster",
        )

    @staticmethod
    def _collect_regional(
        scope: Scope,
        read: Callable[[str, bool], tuple[bytes, str, str]],
        fresh: bool,
        observed: str,
    ) -> Snapshot:
        from limes.public_offices.regional_parsing import parse_regional_page

        p_type = getattr(scope, "parser_type", None) or scope.kind
        raw, digest, retrieved_at = read(scope.url, fresh)
        pages: list[dict[str, str]] = [
            {"url": scope.url, "sha256": digest, "retrieved_at": retrieved_at}
        ]
        obs_dt = datetime.fromisoformat(observed)
        main_page = parse_regional_page(p_type, raw, scope.url, obs_dt)
        members = list(main_page.members)
        historical = list(main_page.historical_members)
        for m in [*members, *historical]:
            m.evidence_hash = digest
            m.evidence_url = scope.url

        item_parser = getattr(scope, "item_parser_type", None) or "govt-profile"
        seen_regional: set[str] = {scope.url}
        for next_url in main_page.next_urls:
            if next_url in seen_regional or len(seen_regional) >= MAX_PAGES:
                continue
            seen_regional.add(next_url)
            sub_raw, sub_digest, sub_retrieved = read(next_url, fresh)
            pages.append({"url": next_url, "sha256": sub_digest, "retrieved_at": sub_retrieved})
            sub_page = parse_regional_page(item_parser, sub_raw, next_url, obs_dt)
            for sm in sub_page.members:
                sm.evidence_hash = sub_digest
                sm.evidence_url = next_url
                members.append(sm)
            for sh in sub_page.historical_members:
                sh.evidence_hash = sub_digest
                sh.evidence_url = next_url
                historical.append(sh)

        expected_ids = sorted(
            m.membership_id or m.external_id for m in members if m.membership_id or m.external_id
        )
        return Snapshot(
            scope=scope.code,
            observed_at=obs_dt,
            members=members,
            historical_members=historical,
            expected_ids=expected_ids,
            expected_count=main_page.expected_count,
            pages=pages,
            term=main_page.term,
            check_basis="official_regional_roster",
        )


def _signature(snapshot: Snapshot) -> str:
    data = snapshot.model_dump(mode="json", exclude={"pages", "consistent"})
    for member in [*data["members"], *data["historical_members"]]:
        member.pop("evidence_hash", None)
        member.pop("locator", None)
        member.pop("profile_evidence_hash", None)
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def selected_scope(code: str) -> Scope:
    from limes.public_offices.catalogue import CATALOGUE_BY_CODE

    try:
        return CATALOGUE_BY_CODE[code]
    except KeyError as exc:
        raise SourceFetchError("unknown public office coverage scope") from exc
