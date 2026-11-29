"""Pure roster parsers for fixture-qualified ALLRIS and SessionNet HTML.

Callers qualify the body, term and link allowlist. Public roster evidence never
turns a faction into party membership or a selected historic day into today.
"""

from __future__ import annotations

import hashlib
import re
from datetime import UTC, datetime, timedelta
from typing import Any
from urllib.parse import parse_qs, urlencode, urljoin, urlsplit, urlunsplit

from lxml import etree, html  # type: ignore[import-untyped]

from limes.errors import SourceParseError

from .models import Member, Page

_IDENTITY_WARNING = (
    "Official roster row has no persistent person identifier; identity review required."
)


def _tree(raw: bytes) -> Any:
    try:
        # libxml honours declared encodings, including the older SessionNet pages.
        return html.fromstring(raw)
    except (etree.ParserError, ValueError) as exc:
        raise SourceParseError("Invalid council HTML") from exc


def _text(node: Any) -> str:
    if node is None:
        return ""
    parts = node.xpath(
        ".//text()[not(ancestor::script) and not(ancestor::style) "
        'and not(ancestor::*[@hidden]) and not(ancestor::*[@aria-hidden="true"])]'
    )
    return " ".join(" ".join(parts).split())


def _cell(row: Any, label: str, *, optional: bool = False) -> Any:
    values = row.xpath("./td[@data-label=$label]", label=label)
    values = [v for v in values if "smc-table-cell-block-" not in (v.get("class") or "")]
    if not values and not optional:
        raise SourceParseError(f"SessionNet required column missing: {label}")
    return values[0] if values else None


def _session_name_cells(row: Any) -> Any:
    return row.xpath(
        './td[contains(concat(" ",normalize-space(@class)," ")," pename ") '
        'or contains(concat(" ",normalize-space(@class)," ")," pelink ")]'
    )


def _session_group(row: Any) -> Any:
    for label in ("Mitgliedschaft", "Fraktion", "Fraktionszugehörigkeit"):
        cell = _cell(row, label, optional=True)
        if cell is not None:
            return cell
    table = row.xpath("ancestor::table[1]")[0]
    # Bielefeld's qualified layout has Name/Mitarbeit columns and mixed
    # faction/function section headings. Those headings cannot safely supply
    # a faction. Other layouts still require their explicit group column.
    headers = set(table.xpath("./thead//th/@class"))
    grouped = table.xpath('.//td[@data-label="Personenüberschrift"]')
    group_columns = table.xpath(
        './/td[@data-label="Mitgliedschaft" or @data-label="Fraktion" '
        'or @data-label="Fraktionszugehörigkeit"]'
    )
    group_headers = table.xpath(
        './thead//th[contains(concat(" ",normalize-space(@class)," ")," pepartei ") '
        'or contains(.,"Fraktion") or contains(.,"Mitgliedschaft")]'
    )
    if {"pename", "amname"} <= headers and grouped and not group_columns and not group_headers:
        return None
    raise SourceParseError("SessionNet required group column missing")


def _day(value: str, *, inclusive_end: bool = False) -> datetime | None:
    if not value.strip():
        return None
    try:
        day = datetime.strptime(value.strip(), "%d.%m.%Y").replace(tzinfo=UTC)
    except ValueError as exc:
        raise SourceParseError(f"Malformed council service date: {value!r}") from exc
    return day + timedelta(days=1) if inclusive_end else day


def _profile(href: str, url: str, kind: str) -> str:
    target = urlsplit(urljoin(url, href))
    origin = urlsplit(url)
    key = "KPLFDNR" if kind == "allris" else "__kpenr"
    query = parse_qs(target.query)
    value = query.get(key, [])
    if (
        target.scheme not in {"http", "https"}
        or target.netloc != origin.netloc
        or len(value) != 1
        or not value[0].isdigit()
    ):
        raise SourceParseError("Malformed or out-of-scope council person identifier")
    return urlunsplit((target.scheme, target.netloc, target.path, urlencode({key: value[0]}), ""))


def discover_council_links(kind: str, raw: bytes, url: str) -> list[str]:
    """Discover same-host public bodies and real term links, never private data."""
    if kind not in {"allris", "sessionnet"}:
        raise SourceParseError("Unsupported council format")
    result: list[str] = []
    allowed = r"/(?:gr010|gr020)$" if kind == "allris" else r"/(?:gr0040|kp0040)\.(?:asp|php)$"
    for anchor in _tree(raw).xpath("//a[@href]"):
        href = anchor.get("href")
        if href.startswith(("#", "javascript:")):
            continue
        candidate = urljoin(url, href)
        parsed = urlsplit(candidate)
        if (
            parsed.scheme in {"http", "https"}
            and parsed.netloc == urlsplit(url).netloc
            and re.search(allowed, parsed.path, re.I)
            and not re.search(r"/(?:gi|ri|personal|login)/", parsed.path, re.I)
            and candidate not in result
        ):
            result.append(candidate)
    return result


def parse_council_page(
    kind: str,
    payload: bytes,
    url: str,
    observed: datetime,
    *,
    body_id: str,
    body_name: str,
    term: str | None = None,
    roster_as_of: datetime | None = None,
    group_body_id: str | None = None,
    group_body_name: str | None = None,
) -> Page:
    """Retain source rows and episodes, failing visibly on malformed required data."""
    if kind not in {"allris", "sessionnet"} or not body_id.strip() or not body_name.strip():
        raise SourceParseError("Council format and official body context required")
    if observed.tzinfo is None or (roster_as_of and roster_as_of.tzinfo is None):
        raise SourceParseError("Council observation/view date requires timezone")
    if bool(group_body_id) != bool(group_body_name):
        raise SourceParseError("Both official group parent identity and name required")
    root = _tree(payload)
    digest = hashlib.sha256(payload).hexdigest()
    expected: int | None = None
    if kind == "allris":
        tables = root.xpath(
            '//table[contains(concat(" ",normalize-space(@class)," ")," dataTable ")]'
        )
        rows = [row for table in tables for row in table.xpath(".//tr[td]")]
        labels = root.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," dateLabel ")]')
        if labels:
            match = re.search(r"(\d+)\s+Mitglieder", _text(labels[0]))
            expected = int(match[1]) if match else None
        dates = root.xpath('//input[@name="panelHeading:dateTextField"]/@value')
        if dates:
            try:
                selected = datetime.strptime(dates[0], "%Y-%m-%d").replace(tzinfo=UTC)
            except ValueError as exc:
                raise SourceParseError("Malformed ALLRIS selected view date") from exc
            if roster_as_of is not None and selected.date() != roster_as_of.date():
                raise SourceParseError("ALLRIS selected view differs from requested date")
            roster_as_of = selected
    else:
        rows = [row for row in root.xpath("//tr[td]") if _session_name_cells(row)]
    if not rows:
        raise SourceParseError("Required council member table missing")
    current: list[Member] = []
    historical: list[Member] = []
    seen: dict[str, Member] = {}
    for number, row in enumerate(rows):
        cells = row.xpath("./td")
        if kind == "allris":
            if cells and "gruppe" in (cells[0].get("class") or "").split():
                continue
            cells = [c for c in cells if "groupselectorcheck" not in (c.get("class") or "")]
            if len(cells) != 5:
                raise SourceParseError("ALLRIS required member columns changed")
            name_cell, role_cell, group_cell, start_cell, end_cell = cells
        else:
            name_cells = _session_name_cells(row)
            if len(name_cells) != 1:
                raise SourceParseError("Ambiguous SessionNet member name column")
            name_cell = name_cells[0]
            role_cell = _cell(row, "Mitarbeit")
            group_cell = _session_group(row)
            start_cell = _cell(row, "Beginn", optional=True)
            end_cell = _cell(row, "Ende", optional=True)
        name, role, group = _text(name_cell), _text(role_cell), _text(group_cell)
        if not name or not role:
            raise SourceParseError("Council member name or role missing")
        start, end = _day(_text(start_cell)), _day(_text(end_cell), inclusive_end=True)
        if start is not None and end is not None and end <= start:
            raise SourceParseError("Council service interval is empty or reversed")
        locator = f"{kind}:member-row:{number + 1}"
        links = name_cell.xpath(".//a[@href]/@href")
        if len(links) > 1:
            raise SourceParseError("Ambiguous council person identifier")
        external = _profile(links[0], url, kind) if links else f"observation:{digest}:{locator}"
        episode = hashlib.sha256(
            "\0".join((external, body_id, role, str(start), str(end), term or "")).encode()
        ).hexdigest()
        member = Member(
            external_id=external,
            membership_id=f"council:{episode}",
            body_id=body_id,
            body_name=body_name,
            name=name,
            profile_url=external if links else url,
            role=role,
            group=group or None,
            group_body_id=group_body_id,
            group_body_name=group_body_name,
            identity_basis="source_identifier" if links else "source_observation",
            term=term,
            service_start=start,
            service_end=end,
            service_precision="day" if start or end else None,
            locator=locator,
            evidence_hash=digest,
            evidence_url=url,
            conflicts=[] if links else [_IDENTITY_WARNING],
        )
        previous = seen.get(member.membership_id or "")
        if previous is not None:
            if previous.name != member.name or previous.group != member.group:
                raise SourceParseError("Conflicting duplicate council membership")
            continue
        seen[member.membership_id or ""] = member
        old_view = roster_as_of is not None and roster_as_of.date() < observed.date()
        old_term = False
        if term:
            years = re.findall(r"\b(?:19|20)\d{2}\b", term)
            old_term = len(years) >= 2 and int(years[-1]) < observed.year
        ended = end is not None and end <= observed
        future = start is not None and start > observed
        (historical if old_view or old_term or ended or future else current).append(member)
    if not seen:
        raise SourceParseError("Council member table contains no members")
    return Page(
        members=current,
        historical_members=historical,
        expected_count=expected,
        term=term,
        next_urls=discover_council_links(kind, payload, url),
        check_basis="official_roster_count_unverified"
        if expected is not None
        else "official_roster_unverified",
    )
