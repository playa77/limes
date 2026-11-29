"""Acquired current/as-of membership and set reconciliation. Reads never acquire data."""

from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta
from typing import Any, Literal

from limes.api.models import native_datetime
from limes.graph.driver import GraphDriver
from limes.public_offices.catalogue import CATALOGUE_BY_CODE, SCOPES
from limes.public_offices.models import (
    BodyCoverage,
    OfficesResponse,
    RosterChoice,
    ScopeCoverage,
    claim_conflicts,
)

MAX_METADATA_ROWS = 5000


def read_offices(
    driver: GraphDriver,
    *,
    scope: str | None = None,
    term: str | None = None,
    body: str | None = None,
    as_of: datetime | None = None,
    believed: datetime | None = None,
    limit: int = 200,
    include_members: bool = True,
) -> OfficesResponse:
    result = OfficesResponse()
    reference = as_of or datetime.now(UTC)
    chosen = [CATALOGUE_BY_CODE[scope]] if scope else list(SCOPES)
    remaining = limit
    for item in chosen:
        coverage = ScopeCoverage(scope=item.code, institution=item.name)
        result.scopes.append(coverage)
        # Choices come from the complete acquired index, independently of response
        # limits and membership filters. They describe evidence, not source coverage.
        choices = driver.read(
            "MATCH (s:RosterSnapshot {scope:$scope}) "
            "WHERE ($as_of IS NULL OR s.observed_at <= $as_of) "
            "AND ($believed IS NULL OR s.created_at <= $believed) "
            "RETURN s.roster_index AS roster_index, s.term AS term "
            "ORDER BY s.observed_at DESC, s.created_at DESC, s.entity_id LIMIT 1",
            {"scope": item.code, "as_of": as_of, "believed": believed},
            30,
        )
        if choices:
            choice_rows = json.loads(choices[0].get("roster_index") or "[]")
            seen_choices: set[tuple[str | None, ...]] = set()
            for entry in choice_rows or [{"term": choices[0].get("term")}]:
                choice_key = tuple(
                    entry.get(key)
                    for key in ("body", "institution", "term", "role", "membership_kind")
                )
                if choice_key not in seen_choices:
                    seen_choices.add(choice_key)
                    if len(result.choices) >= MAX_METADATA_ROWS:
                        result.metadata_truncated = True
                        break
                    result.choices.append(RosterChoice(
                        membership_kind=entry.get("membership_kind", "office"),
                        scope=item.code, body=entry.get("body"),
                        institution=entry.get("institution"), term=entry.get("term"),
                        role=entry.get("role"),
                    ))
        rows = driver.read(
            "MATCH (s:RosterSnapshot {scope:$scope}) "
            "WHERE ($as_of IS NULL OR s.observed_at <= $as_of) "
            "AND ($believed IS NULL OR s.created_at <= $believed) "
            "AND ($term IS NULL OR s.term=$term OR s.term_index CONTAINS $term_token OR EXISTS { "
            "MATCH (m:RosterMembership {snapshot_id:s.entity_id}) WHERE m.term=$term }) "
            "WITH s ORDER BY s.observed_at DESC, s.created_at DESC, s.entity_id LIMIT 1 "
            "OPTIONAL MATCH (c:RosterLoadCheck {snapshot_id:s.entity_id}) "
            "WHERE $believed IS NULL OR c.checked_at <= $believed "
            "WITH s,c ORDER BY c.checked_at DESC LIMIT 1 "
            "OPTIONAL MATCH (r:IngestionRun {run_id:coalesce(c.run_id,s.run_id)}) "
            "RETURN properties(s) AS snapshot, r.finished_at AS run_finished, "
            "r.errors AS run_errors",
            {"scope": item.code, "as_of": as_of, "believed": believed, "term": term,
             "term_token": json.dumps(term, ensure_ascii=False) if term is not None else None},
            30,
        )
        failures = driver.read(
            "MATCH (s:Source {source_id:$source}) RETURN s.office_failure AS failure, "
            "s.office_failed_at AS failed_at, s.last_success_at AS success",
            {"source": "public_offices_" + item.code},
            30,
        )
        if not rows:
            coverage.diagnosis.append("No acquired roster for this scope/time/term.")
            if failures and failures[0].get("failure"):
                failed_at = native_datetime(failures[0].get("failed_at"))
                if not believed or (failed_at is not None and failed_at <= believed):
                    coverage.status = "failed"
                    coverage.diagnosis.append(str(failures[0]["failure"]))
            continue
        snapshot: dict[str, Any] = rows[0]["snapshot"]
        coverage.snapshot_id = str(snapshot["entity_id"])
        coverage.observed_at = native_datetime(snapshot["observed_at"])
        coverage.term = snapshot.get("term")
        coverage.check_basis = snapshot.get("check_basis")
        coverage.expected = snapshot.get("expected_count")
        index = json.loads(snapshot.get("roster_index") or "[]")
        expected_ids = set(json.loads(snapshot["expected_ids"]))
        if snapshot.get("roster_index") and (term is not None or body is not None):
            index = json.loads(snapshot["roster_index"])
            expected_ids = {
                item["key"] for item in index
                if (term is None and item["current"] or term is not None and item["term"] == term)
                and (body is None or item["body"] == body)
            }
            # A whole-roster count does not independently certify a subset.
            coverage.expected = None
            if not expected_ids:
                coverage.status = "missing"
                coverage.diagnosis.append("No acquired membership for this body/term.")
                continue
        elif body is not None:
            coverage.diagnosis.append("This legacy snapshot has no sourced body index.")
            continue
        coverage.acquired = len(expected_ids)
        coverage.stale = bool(
            coverage.observed_at and coverage.observed_at < reference - timedelta(days=7)
        )
        members = driver.read(
            "MATCH (m:RosterMembership {snapshot_id:$snapshot})"
            "-[binding:ROSTER_PERSON]->(p:Person) "
            "WHERE ($term IS NOT NULL OR coalesce(m.is_current,true)) AND "
            "($term IS NULL OR m.term=$term) AND ($body IS NULL OR m.body_id=$body) AND "
            "($believed IS NULL OR binding.recorded_at <= $believed) "
            "CALL (m) { OPTIONAL MATCH (r:PersonIdentityReview {external_id:m.external_id}) "
            "WHERE $believed IS NULL OR r.recorded_at <= $believed "
            "RETURN r ORDER BY r.recorded_at DESC LIMIT 1 } "
            "OPTIONAL MATCH (canonical:Person {entity_id:r.person_id}) "
            "RETURN DISTINCT properties(m) AS member, "
            "coalesce(canonical.entity_id,p.entity_id) AS person_id, "
            "coalesce(canonical.label,p.label) AS person_label, properties(r) AS identity_review "
            "ORDER BY member.external_id LIMIT 5001",
            {"snapshot": snapshot["entity_id"], "believed": believed, "term": term, "body": body},
            30,
        )
        actual_ids: set[str] = set()
        persons: set[str] = set()
        for row in members:
            member = {
                k: (v.to_native() if hasattr(v, "to_native") else v)
                for k, v in dict(row["member"]).items()
            }
            if member.get("identity_basis") == "source_observation":
                member["identity_status"] = "candidate_review_required"
            if row.get("identity_review"):
                member["identity_status"] = "operator_reviewed"
                member["identity_review_evidence"] = row["identity_review"]["evidence_hash"]
                member["identity_review_note"] = row["identity_review"]["note"]
            member["conflicts"] = claim_conflicts(
                json.loads(str(member.get("conflicts") or "[]")), member.get("identity_basis")
            )
            member.setdefault("membership_kind", "office")
            for field in (
                "office_id",
                "service_start",
                "service_end",
                "party_label",
                "group_label",
                "constituency",
                "mandate_kind",
                "term",
                "represented_land",
                "profile_member_class",
                "profile_evidence_hash",
                "service_precision",
                "source_updated_text",
            ):
                member.setdefault(field, None)
            prefix = f"official:{item.code}:"
            actual_ids.add(str(member.get("membership_key") or
                               str(member["external_id"]).removeprefix(prefix)))
            persons.add(str(row["person_id"]))
            if member.get("identity_status") == "candidate_review_required":
                coverage.unresolved += 1
            # Observation-as-of and source-provided service intervals are
            # independent filters; missing dates stay explicitly unknown.
            if as_of:
                start = member.get("service_start")
                end = member.get("service_end")
                if (isinstance(start, datetime) and start > as_of) or (
                    isinstance(end, datetime) and end <= as_of
                ):
                    continue
            if not include_members:
                continue
            if remaining:
                member["person_id"] = row["person_id"]
                member["person_label"] = row["person_label"]
                result.members.append(member)
                remaining -= 1
            else:
                result.truncated = True
        coverage.loaded = len(actual_ids)
        coverage.distinct_persons = len(persons)
        coverage.failed_rows = len(expected_ids - actual_ids)
        conflicts = sum(
            bool(claim_conflicts(json.loads(str(row["member"].get("conflicts") or "[]")),
                                 row["member"].get("identity_basis"))) for row in members
        )
        coverage.failed_rows += conflicts
        if len(members) > 5000 or actual_ids != expected_ids:
            coverage.status = "partial"
            coverage.diagnosis.append("Persisted member set differs from official acquired IDs.")
        elif coverage.unresolved:
            coverage.status = "partial"
            coverage.diagnosis.append(
                "Name candidates require verified identity evidence; no name-only merge."
            )
        elif coverage.expected is None:
            coverage.status = "unverified"
            coverage.diagnosis.append(
                "Official directory set reconciled; independent serving count unavailable."
            )
        else:
            coverage.status = "reconciled"
        if conflicts:
            coverage.status = "partial"
            coverage.diagnosis.append(
                "Official roster/profile claims conflict; inspect retained evidence."
            )
        run_finished = native_datetime(rows[0].get("run_finished"))
        if (
            run_finished is None
            or rows[0].get("run_errors") != 0
            or (believed is not None and run_finished > believed)
        ):
            coverage.status = "failed" if rows[0].get("run_errors") else "partial"
            coverage.diagnosis.append(
                "Snapshot ingestion is incomplete or failed; no successful coverage checkpoint."
            )
        coverage.diagnosis.extend(json.loads(snapshot.get("source_updates") or "[]"))
        if coverage.stale:
            coverage.diagnosis.append("Roster observation is older than seven days.")
        if failures and failures[0].get("failure"):
            failed_at = native_datetime(failures[0].get("failed_at"))
            if not believed or (failed_at is not None and failed_at <= believed):
                coverage.status = "failed"
                coverage.diagnosis.append(str(failures[0]["failure"]))
        groups = _body_coverage(coverage, index, members, term=term, body=body)
        available = MAX_METADATA_ROWS - len(result.bodies)
        result.bodies.extend(groups[:available])
        result.metadata_truncated |= len(groups) > available
    if result.truncated:
        result.diagnosis.append("Member response truncated; select a scope or narrower term/time.")
    if result.metadata_truncated:
        result.diagnosis.append(
            "Coverage/choice metadata truncated; select a narrower scope/body/term."
        )
    if (result.scopes and not result.metadata_truncated
            and all(s.status == "reconciled" and not s.stale for s in result.scopes)
            and all(b.status == "reconciled" and not b.stale for b in result.bodies)):
        result.coverage_status = "reconciled"
    result.diagnosis.append(
        "Current means observed on the dated official serving roster. Unknown service dates "
        "remain unknown; an absent row does not establish a resignation date. "
        "Freshness measures observation age; provider update time may remain unknown. "
        "Coverage scopes and mandate observations are not distinct-person national totals."
    )
    return result


def _body_coverage(
    scope: ScopeCoverage,
    index: list[dict[str, Any]],
    members: list[dict[str, Any]],
    *,
    term: str | None,
    body: str | None,
) -> list[BodyCoverage]:
    """One bounded acquired-index pass; missing loaded groups remain visible.

    Whole-source independent counts never certify a body/role/term subset.
    This index contains acquired episodes only; unacquired required channels
    still need the qualified catalogue before source completeness can be claimed.
    """
    groups: dict[tuple[str, str | None, str | None, str], dict[str, Any]] = {}
    for entry in index:
        body_id = entry.get("body")
        if not body_id or (body is not None and body_id != body):
            continue
        if (term is None and not entry["current"]) or (term is not None and entry["term"] != term):
            continue
        key = (body_id, entry.get("role"), entry.get("term"),
               entry.get("membership_kind", "office"))
        group = groups.setdefault(key, {"name": entry.get("institution") or body_id, "ids": set(),
                                        "kind": entry.get("membership_kind", "office")})
        group["ids"].add(entry["key"])
    loaded: dict[tuple[str, str | None, str | None, str], list[dict[str, Any]]] = {}
    for row in members:
        entry = row["member"]
        key = (entry.get("body_id"), entry.get("role"), entry.get("term"),
               entry.get("membership_kind", "office"))
        loaded.setdefault(key, []).append(row)
    result = []
    for key, group in groups.items():
        rows = loaded.get(key, [])
        ids = {r["member"].get("membership_key") for r in rows}
        conflicts = sum(bool(claim_conflicts(
            json.loads(r["member"].get("conflicts") or "[]"), r["member"].get("identity_basis")
        )) for r in rows)
        unresolved = sum((r["member"].get("identity_status") == "candidate_review_required"
                          or r["member"].get("identity_basis") == "source_observation")
                         and not r.get("identity_review") for r in rows)
        status: Literal["unverified", "partial", "failed"] = "unverified"
        diagnosis = ["Independent serving count for this body/role/term is unavailable."]
        if ids != group["ids"] or conflicts or unresolved:
            status = "partial"
            diagnosis.append("Acquired membership set is missing, conflicting or unresolved.")
        if scope.status == "failed":
            status = "failed"
        result.append(BodyCoverage(
            scope=scope.scope, institution=group["name"], body=key[0], role=key[1], term=key[2],
            membership_kind=group["kind"],
            snapshot_id=scope.snapshot_id, observed_at=scope.observed_at,
            acquired=len(group["ids"]), loaded=len(ids),
            distinct_persons=len({r["person_id"] for r in rows}),
            failed_rows=len(group["ids"] - ids) + conflicts, unresolved=unresolved,
            stale=scope.stale, check_basis="acquired_body_role_term_set", status=status,
            diagnosis=diagnosis + (["Snapshot ingestion is incomplete."]
                                    if scope.status == "failed" else []),
        ))
    return result
