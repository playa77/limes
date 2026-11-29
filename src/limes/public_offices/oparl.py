"""Pure OParl 1.0/1.1 roster parsing; transport and completeness remain caller-owned."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from typing import Any
from urllib.parse import urljoin, urlsplit

from limes.errors import SourceParseError
from limes.public_offices.models import Member, Snapshot


@dataclass
class OparlPage:
    objects: list[dict[str, Any]]
    next_urls: list[str]
    total: int | None = None


def _url(value: Any) -> str:
    if not isinstance(value, str) or urlsplit(value).scheme not in ("http", "https"):
        raise SourceParseError("OParl: required absolute HTTP identifier missing")
    if not urlsplit(value).netloc:
        raise SourceParseError("OParl: identifier has no host")
    return value


def _kind(obj: dict[str, Any]) -> str:
    value = obj.get("type")
    if value is None and obj.get("deleted") is True:
        return "Deleted"
    if not isinstance(value, str):
        raise SourceParseError("OParl: object type missing")
    for version in ("1.0", "1.1"):
        for scheme in ("http", "https"):
            prefix = f"{scheme}://schema.oparl.org/{version}/"
            if value.startswith(prefix):
                return value[len(prefix) :]
    raise SourceParseError("OParl: unsupported schema version")


def merge_oparl_objects(
    target: dict[str, dict[str, Any]],
    objects: list[dict[str, Any]],
) -> None:
    """Index linked/embedded objects identically; never overwrite a contradiction."""
    for obj in objects:
        if not isinstance(obj, dict):
            raise SourceParseError("OParl: non-object in object list")
        identifier = _url(obj.get("id"))
        _kind(obj)
        if identifier in target and target[identifier] != obj:
            raise SourceParseError(f"OParl: conflicting duplicate ID {identifier}")
        target[identifier] = obj
        if _kind(obj) == "Person":
            memberships = obj.get("membership", [])
            if not isinstance(memberships, list):
                raise SourceParseError("OParl: person membership must be a list")
            merge_oparl_objects(target, [m for m in memberships if isinstance(m, dict)])
            if any(not isinstance(m, (dict, str)) for m in memberships):
                raise SourceParseError("OParl: malformed membership reference")


def parse_oparl_page(raw: bytes, url: str) -> OparlPage:
    """Parse one object/list page, preserving pagination without inferring coverage."""
    try:
        document = json.loads(raw)
    except (ValueError, UnicodeDecodeError) as exc:
        raise SourceParseError("OParl: invalid JSON") from exc
    if not isinstance(document, dict):
        raise SourceParseError("OParl: response must be an object")
    rows = document.get("data", [document])
    if not isinstance(rows, list):
        raise SourceParseError("OParl: data must be a list")
    index: dict[str, dict[str, Any]] = {}
    merge_oparl_objects(index, rows)
    links = document.get("links", {})
    pagination = document.get("pagination", {})
    if not isinstance(links, dict) or not isinstance(pagination, dict):
        raise SourceParseError("OParl: malformed pagination")
    next_value = links.get("next")
    if next_value is not None and not isinstance(next_value, str):
        raise SourceParseError("OParl: next link must be a URL")
    next_urls = [_url(urljoin(url, next_value))] if next_value else []
    total = pagination.get("totalElements")
    if total is not None and (type(total) is not int or total < len(rows)):
        raise SourceParseError("OParl: invalid totalElements")
    return OparlPage(list(index.values()), next_urls, total)


def _day(obj: dict[str, Any], key: str, *, inclusive_end: bool = False) -> datetime | None:
    value = obj.get(key)
    if value is None:
        return None
    try:
        if not isinstance(value, str):
            raise ValueError("not a date string")
        parsed = date.fromisoformat(value)
        if parsed.isoformat() != value:
            raise ValueError("not an ISO calendar date")
        result = datetime.combine(parsed, datetime.min.time(), UTC)
        return result + timedelta(days=1) if inclusive_end else result
    except (ValueError, OverflowError) as exc:
        raise SourceParseError(f"OParl: malformed {key} on {obj.get('id')}") from exc


def assemble_oparl_snapshot(
    scope: str,
    body: dict[str, Any],
    objects: dict[str, dict[str, Any]],
    observed: datetime,
    evidence: dict[str, dict[str, str]],
    *,
    organization_kinds: dict[str, str],
    term_ids: dict[str, str] | None = None,
    group_parents: dict[str, str] | None = None,
) -> Snapshot:
    """Assemble qualified organizations only; independent roster reconciliation is external.

    Organization classification is a source-qualified mapping, never a guess from
    names that could turn company boards into council committees. Unknown required
    objects are errors. Calendar end dates are inclusive in OParl and converted to
    the graph's half-open UTC service intervals.
    """
    if observed.tzinfo is None:
        raise SourceParseError("OParl: observation requires a timezone")
    body_id = _url(body.get("id"))
    if _kind(body) != "Body" or not body.get("name"):
        raise SourceParseError("OParl: qualified Body missing")
    index: dict[str, dict[str, Any]] = {}
    for key, value in objects.items():
        if key != value.get("id"):
            raise SourceParseError("OParl: object index does not match identifier")
    merge_oparl_objects(index, [body, *objects.values()])
    for value in index.values():
        if value.get("body") is not None and value["body"] != body_id:
            raise SourceParseError(f"OParl: object belongs to another Body: {value['id']}")
    memberships = [
        o for o in index.values() if _kind(o) == "Membership" and not o.get("deleted", False)
    ]
    required: set[str] = set()
    for value in memberships:
        for key in ("person", "organization", "onBehalfOf"):
            if key == "onBehalfOf" and key not in value:
                continue
            required.add(_url(value.get(key)))
    for value in index.values():
        if _kind(value) == "Person":
            required.update(_url(m) for m in value.get("membership", []) if isinstance(m, str))
    missing = sorted(required - index.keys())
    if missing:
        raise SourceParseError(f"OParl: unresolved required IDs ({len(missing)}): {missing[:20]}")
    for person in index.values():
        if _kind(person) != "Person":
            continue
        for reference in person.get("membership", []):
            membership_id = reference["id"] if isinstance(reference, dict) else reference
            membership = index[membership_id]
            if _kind(membership) != "Membership" or membership.get("person") != person["id"]:
                raise SourceParseError("OParl: Person membership back-reference mismatch")
    unknown = sorted(
        {o["organization"] for o in memberships if o["organization"] not in organization_kinds}
    )
    if unknown:
        raise SourceParseError(f"OParl: unqualified organizations ({len(unknown)}): {unknown[:20]}")
    terms: list[tuple[dict[str, Any], datetime | None, datetime | None]] = []
    for value in index.values():
        if _kind(value) == "LegislativeTerm":
            start, end = _day(value, "startDate"), _day(value, "endDate", inclusive_end=True)
            if start is not None and end is not None and end <= start:
                raise SourceParseError("OParl: empty legislative term interval")
            terms.append((value, start, end))
    members: list[Member] = []
    historical: list[Member] = []
    for episode in memberships:
        person, organization = index[episode["person"]], index[episode["organization"]]
        if _kind(person) != "Person" or _kind(organization) != "Organization":
            raise SourceParseError("OParl: membership references wrong object types")
        if person.get("deleted") or organization.get("deleted"):
            raise SourceParseError("OParl: active membership references deleted object")
        kind = organization_kinds[organization["id"]]
        if kind not in {"council", "committee", "district", "administration", "group"}:
            raise SourceParseError("OParl: unsupported qualified organization kind")
        start = _day(episode, "startDate")
        end = _day(episode, "endDate", inclusive_end=True)
        if start is not None and end is not None and end <= start:
            raise SourceParseError("OParl: empty membership service interval")
        matching = [
            (term, a, b)
            for term, a, b in terms
            if start is not None
            and a is not None
            and a <= start
            and (b is None or start < b)
            and (end is None or b is None or end <= b)
        ]
        term_name = None
        if len(matching) == 1:
            term = matching[0][0]
            term_name = (term_ids or {}).get(term["id"], term.get("name"))
        group = organization if kind == "group" else None
        if episode.get("onBehalfOf"):
            group = index[episode["onBehalfOf"]]
            if _kind(group) != "Organization" or organization_kinds.get(group["id"]) != "group":
                raise SourceParseError("OParl: onBehalfOf is not a qualified Fraktion")
        parent = None
        if group is not None:
            parent_id = (group_parents or {}).get(group["id"])
            councils = [key for key, value in organization_kinds.items() if value == "council"]
            if parent_id is None and len(councils) == 1:
                parent_id = councils[0]
            if parent_id not in index or organization_kinds.get(parent_id) != "council":
                raise SourceParseError("OParl: Fraktion parent council is unresolved or ambiguous")
            parent = index[parent_id]
        represented_body = parent if kind == "group" else organization
        assert represented_body is not None
        page_evidence = evidence.get(episode["id"], evidence.get(person["id"], {}))
        try:
            row = Member(
                external_id=person["id"],
                membership_id=episode["id"],
                membership_kind="group" if kind == "group" else "office",
                body_id=represented_body["id"],
                body_name=represented_body["name"],
                name=person["name"],
                profile_url=person["id"],
                locator=episode["id"],
                role=episode.get("role") or "member",
                term=term_name,
                group=group.get("name") if group else None,
                group_body_id=parent["id"] if parent else None,
                group_body_name=parent["name"] if parent else None,
                service_start=start,
                service_end=end,
                service_precision="day" if start is not None or end is not None else None,
                evidence_hash=page_evidence.get("hash", ""),
                evidence_url=page_evidence.get("url", episode["id"]),
            )
        except (KeyError, ValueError) as exc:
            raise SourceParseError(f"OParl: invalid membership {episode['id']}") from exc
        (historical if end is not None and end <= observed else members).append(row)
    return Snapshot(
        scope=scope,
        observed_at=observed,
        members=members,
        historical_members=historical,
        expected_ids=sorted(m.membership_id for m in members if m.membership_id is not None),
        pages=list(evidence.values()),
        consistent=False,
        check_basis="unverified_oparl_roster",
    )
