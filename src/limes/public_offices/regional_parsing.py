"""Pure, source-specific NRW regional parsers; observations never prove identity.

No network, contacts, financial disclosures or inferred party membership are used.
Missing independent counts remain unknown, and published count mismatches survive.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import UTC, datetime
from urllib.parse import urljoin, urlsplit

from lxml import html  # type: ignore[import-untyped]

from .models import Member, Page

_MONTHS = {
    m: i
    for i, m in enumerate(
        (
            "Januar",
            "Februar",
            "März",
            "April",
            "Mai",
            "Juni",
            "Juli",
            "August",
            "September",
            "Oktober",
            "November",
            "Dezember",
        ),
        1,
    )
}
_BODIES = (
    ("Wirtschaft, Industrie", "mwike"),
    ("Finanzen", "fm"),
    ("Innern", "im"),
    ("Kinder, Jugend", "mkjfgfi"),
    ("Arbeit, Gesundheit", "mags"),
    ("Schule und Bildung", "msb"),
    ("Heimat, Kommunales", "mhkbd"),
    ("Justiz", "jm"),
    ("Umwelt, Naturschutz", "munv"),
    ("Landwirtschaft", "mlv"),
    ("Kultur und Wissenschaft", "mkw"),
)
_RP = {
    "www.bra.nrw.de": ("059", "Arnsberg"),
    "www.bezreg-detmold.nrw.de": ("057", "Detmold"),
    "www.brd.nrw.de": ("051", "Düsseldorf"),
    "www.bezreg-koeln.nrw.de": ("053", "Köln"),
    "www.brms.nrw.de": ("055", "Münster"),
}


def _text(node: object) -> str:
    return " ".join(" ".join(node.itertext()).split())  # type: ignore[attr-defined]


def _class(name: str) -> str:
    return f'contains(concat(" ", normalize-space(@class), " "), " {name} ")'


def _date(text: str) -> tuple[datetime | None, str | None]:
    # Only source service clauses, never birth/publication/video dates.
    match = re.search(
        r"(?:[Ss]eit(?: dem)?|leitet seit)\s+(?:(\d{1,2})\.\s*)?("
        + "|".join(_MONTHS)
        + r")\s+(\d{4})",
        text,
    )
    if match:
        day, month, year = match.groups()
        return datetime(
            int(year), _MONTHS[month], int(day or 1), tzinfo=UTC
        ), "day" if day else "month"
    match = re.search(r"[Ss]eit\s+(\d{4})(?:\D|$)", text)
    return (datetime(int(match[1]), 1, 1, tzinfo=UTC), "year") if match else (None, None)


def _member(
    payload: bytes,
    url: str,
    locator: str,
    name: str,
    role: str,
    body_id: str,
    body_name: str,
    *,
    person_id: str | None = None,
    start: datetime | None = None,
    precision: str | None = None,
    group: str | None = None,
    term: str | None = None,
    mandate_kind: str | None = None,
) -> Member:
    digest = hashlib.sha256(payload).hexdigest()
    external = person_id or f"observation:{digest}:{locator}"
    episode = hashlib.sha256(f"{body_id}\0{role}\0{external}".encode()).hexdigest()
    source_date_text = None
    service_evidence: list[dict[str, str]] = []
    if precision in ("month", "year"):
        # Coarse dates are source wording, not a manufactured first calendar day.
        root = html.fromstring(payload.decode("utf-8"))
        candidates = root.xpath(
            f".//*[{_class('text-image-header-event__intro')}] | .//p"
        )
        for candidate in candidates:
            clause = re.search(r"\b[Ss]eit\b[^.!?]*(?:[.!?]|$)", _text(candidate))
            if clause:
                source_date_text = clause[0]
                service_evidence = [{"text": source_date_text, "precision": precision}]
                break
    return Member(
        external_id=external,
        identity_basis="source_identifier" if person_id else "source_observation",
        membership_id=f"regional:{episode}",
        body_id=body_id,
        body_name=body_name,
        name=name,
        profile_url=person_id or url,
        role=role,
        group=group,
        group_body_id=body_id if group else None,
        group_body_name=body_name if group else None,
        term=term,
        mandate_kind=mandate_kind,
        service_start=start if precision == "day" else None,
        service_precision=precision,
        source_updated_text=source_date_text,
        service_evidence=service_evidence,
        locator=locator,
        evidence_hash=digest,
        evidence_url=url,
        # Identity uncertainty is carried by identity_basis for review; it is
        # not a source contradiction that would survive a successful review.
        conflicts=[],
    )


def _profile(root: object, payload: bytes, url: str) -> Page:
    names = root.xpath(".//h1")  # type: ignore[attr-defined]
    roles = root.xpath(f".//*[{_class('text-image-header-event__subline')}]//h2")  # type: ignore[attr-defined]
    intros = root.xpath(f".//*[{_class('text-image-header-event__intro')}]")  # type: ignore[attr-defined]
    history = root.xpath(f".//*[{_class('basic-page-template__column--preface')}]")  # type: ignore[attr-defined]
    if len(names) != 1 or not roles or not intros:
        raise ValueError("government profile required heading, role or introduction missing")
    name, role, intro = _text(names[0]), _text(roles[0]), _text(intros[0])
    if not any(
        p in urlsplit(url).path
        for p in (
            "/landeskabinett/",
            "/staatssekretaerinnen-und-staatssekretaere/",
            "/ministerpraesident/hendrik-wuest",
        )
    ):
        raise ValueError("government person profile path is unqualified")
    body = next((key for phrase, key in _BODIES if phrase in role), "staatskanzlei")
    body_name = (
        "Staatskanzlei Nordrhein-Westfalen"
        if body == "staatskanzlei"
        else (
            role.replace("Staatssekretärin im ", "")
            .replace("Staatssekretär im ", "")
            .replace("Ministerin für ", "Ministerium für ")
            .replace("Minister für ", "Ministerium für ")
            .replace("Minister der ", "Ministerium der ")
            .replace("Minister des ", "Ministerium des ")
        )
    )
    combined_chief = "Chef der Staatskanzlei" in role
    if combined_chief:
        role = role.split(" und Chef der Staatskanzlei")[0]
    start, precision = _date(intro)
    # Prefer an explicit day-precise service clause in the source biography.
    for section in history:
        for paragraph in section.xpath(".//p"):
            text = _text(paragraph)
            candidate, candidate_precision = _date(text)
            if candidate_precision == "day" and ("Staatssekretär" in text or "Minister" in text):
                if start is None or (
                    candidate and candidate.year == start.year and candidate.month == start.month
                ):
                    start, precision = candidate, candidate_precision
    items = [
        _member(
            payload,
            url,
            "profile:primary",
            name,
            role,
            f"nw:05:landesregierung:{body}",
            body_name,
            person_id=url,
            start=start,
            precision=precision,
        )
    ]
    details = " ".join(_text(s) for s in history)
    if "stellvertretende Ministerpräsidentin" in details:
        items.append(
            _member(
                payload,
                url,
                "profile:deputy",
                name,
                "stellvertretende Ministerpräsidentin",
                "nw:05:landesregierung",
                "Landesregierung Nordrhein-Westfalen",
                person_id=url,
                start=start,
                precision=precision,
            )
        )
    if combined_chief:
        items.append(
            _member(
                payload,
                url,
                "profile:chief",
                name,
                "Chef der Staatskanzlei",
                "nw:05:landesregierung:staatskanzlei",
                body_name,
                person_id=url,
                start=start,
                precision=precision,
            )
        )
    if "Amtschef" in intro:
        items.append(
            _member(
                payload,
                url,
                "profile:amtschef",
                name,
                "Amtschef der Staatskanzlei",
                "nw:05:landesregierung:staatskanzlei",
                "Staatskanzlei Nordrhein-Westfalen",
                person_id=url,
                start=start,
                precision=precision,
            )
        )
        extra = re.search(
            r"Seit ([^.]+) ist er zudem Staatssekretär für Bundesangelegenheiten und Medien", intro
        )
        if extra:
            extra_start, extra_precision = _date("Seit " + extra[1])
            # The title is an additional dated office, not a replacement for Amtschef.
            items[0] = _member(
                payload,
                url,
                "profile:secretary",
                name,
                "Staatssekretär",
                "nw:05:landesregierung:staatskanzlei",
                "Staatskanzlei Nordrhein-Westfalen",
                person_id=url,
                start=start,
                precision=precision,
            )
            items.append(
                _member(
                    payload,
                    url,
                    "profile:federal-media",
                    name,
                    "Staatssekretär für Bundesangelegenheiten und Medien",
                    "nw:05:landesregierung:staatskanzlei",
                    "Staatskanzlei Nordrhein-Westfalen",
                    person_id=url,
                    start=extra_start,
                    precision=extra_precision,
                )
            )
    return Page(members=items)


def _rvr(payload: bytes, url: str) -> Page:
    data = json.loads(payload)
    if (
        not isinstance(data, dict)
        or data.get("id") != "VV"
        or data.get("parent_organization", {}).get("id") != "RVR"
    ):
        raise ValueError("RVR response is not the qualified RVR/VV body")
    items: list[Member] = []
    seen: set[str] = set()
    for faction in data.get("factions", []):
        for row in faction.get("members", []):
            raw_id = row.get("id")
            if isinstance(raw_id, bool) or not isinstance(raw_id, (int, str)):
                raise ValueError("RVR malformed person identifier")
            person = str(raw_id)
            if not re.fullmatch(r"[0-9]+", person):
                raise ValueError("RVR malformed person identifier")
            pivot = row.get("pivot", {})
            if not person or not row.get("fullName") or not pivot.get("funktion"):
                raise ValueError("RVR required person or role missing")
            if person in seen:
                raise ValueError("RVR duplicate person in same assembly")
            seen.add(person)
            items.append(
                _member(
                    payload,
                    url,
                    f"VV/person:{person}",
                    row["fullName"],
                    pivot["funktion"],
                    "nw:05:rvr:VV",
                    data["name"],
                    person_id=f"https://ruhrparlament.de/profile?id={person}",
                    group=faction.get("name"),
                    mandate_kind="voting"
                    if str(pivot.get("Stimmberechtigt", "")).lower() == "ja"
                    else "non-voting",
                )
            )
    if not items:
        raise ValueError("RVR required roster empty")
    return Page(members=items)


def parse_regional_page(kind: str, payload: bytes, url: str, observed: datetime) -> Page:
    """Parse only a qualified page kind; retain partial identity/count evidence.

    ``observed`` is intentionally never used to fabricate individual service dates.
    Transport must validate exact registered hosts/paths before calling this parser.
    """
    if observed.tzinfo is None:
        raise ValueError("observation requires a timezone")
    if kind == "rvr-json":
        return _rvr(payload, url)
    root = html.fromstring(payload.decode("utf-8"))
    mains = root.xpath("//main")
    if not mains:
        raise ValueError("regional page main content missing")
    main = mains[0]
    if kind == "govt-profile":
        return _profile(main, payload, url)
    if kind == "govt-directory":
        links = []
        for a in main.xpath(f".//*[{_class('content-teaser')}]//a[@href]"):
            target = urljoin(url, a.get("href"))
            parsed = urlsplit(target)
            if (
                parsed.scheme == "https"
                and parsed.hostname == "www.land.nrw"
                and any(
                    parsed.path.startswith(path)
                    for path in (
                        "/landeskabinett/",
                        "/staatssekretaerinnen-und-staatssekretaere/",
                        "/ministerpraesident/hendrik-wuest",
                    )
                )
                and target not in links
            ):
                links.append(target)
        if not links:
            raise ValueError("government directory has no qualified profile links")
        return Page(next_urls=links)
    if kind == "rp":
        host = urlsplit(url).hostname
        if host not in _RP:
            raise ValueError("unqualified Regierungsbezirk host")
        code, place = _RP[host]
        text = _text(main)
        patterns = (
            r"([A-ZÄÖÜ][\wäöüß.-]+(?: [A-ZÄÖÜ][\wäöüß.-]+){1,3}) leitet seit",
            r"Ihre (.+?) [–—-] Regierungspräsidentin",
            r"Der Regierungspräsident ([A-ZÄÖÜ][\wäöüß.-]+ [A-ZÄÖÜ][\wäöüß.-]+) wurde",
            r"([A-ZÄÖÜ][\wäöüß.-]+ [A-ZÄÖÜ][\wäöüß.-]+) seit (?:\d{4})",
        )
        candidate_texts = [_text(p) for p in main.xpath(".//p")] + [text]
        match = next(
            (
                m
                for part in candidate_texts
                for pattern in patterns
                if (m := re.search(pattern, part))
            ),
            None,
        )
        if not match:
            raise ValueError("current Regierungspräsident identity section missing")
        name = re.sub(r"^(?:Regierungspräsident(?:in)? )+", "", match[1])
        if "Kontakt" in text:
            text = text.split("Kontakt")[0]
        start, precision = _date(text)
        return Page(
            members=[
                _member(
                    payload,
                    url,
                    "rp:current",
                    name,
                    "Regierungspräsidentin" if "präsidentin" in match[0] else "Regierungspräsident",
                    f"nw:{code}:bezirksregierung",
                    f"Bezirksregierung {place}",
                    start=start,
                    precision=precision,
                )
            ]
        )
    if kind == "lvr-assembly":
        tables = main.xpath('.//table[@id="table_mitglieder"]')
        if len(tables) != 1:
            raise ValueError("LVR assembly member table missing")
        expected = re.search(r"Anzahl Mitglieder:\s*(\d+)", _text(main))
        items: list[Member] = []
        group = None
        seen = set()
        for tr in tables[0].xpath(".//tr"):
            names = tr.xpath(f".//td[{_class('column-gesamteBezeichnung')}]//a[@href]")
            if not names:
                continue
            groups = tr.xpath(f".//th[{_class('column-fraktion')}]")
            if groups:
                group = _text(groups[0])
            roles = tr.xpath(f".//td[{_class('column-funktion')}]")
            target = urljoin(url, names[0].get("href"))
            if (
                urlsplit(target).hostname != "lavema.lvr.de"
                or not urlsplit(target).path.startswith("/personen/")
                or not roles
            ):
                raise ValueError("LVR required person link or role invalid")
            if target in seen:
                raise ValueError("LVR conflicting duplicate person link")
            seen.add(target)
            items.append(
                _member(
                    payload,
                    url,
                    f"assembly/row:{len(items)}",
                    _text(names[0]),
                    _text(roles[0]),
                    "nw:05:lvr:landschaftsversammlung",
                    "Landschaftsversammlung Rheinland",
                    person_id=target,
                    group=group,
                )
            )
        if not items:
            raise ValueError("LVR required member rows missing")
        return Page(
            members=items,
            expected_count=int(expected[1]) if expected else None,
            check_basis="official_body_metadata" if expected else "official_directory_set",
        )
    if kind == "lwl-disclosure":
        rows = main.xpath(f'.//h2[{_class("text")}][@data-component-part="quicklink-link-text"]')
        if not rows:
            raise ValueError("LWL member disclosure headings missing or challenge returned")
        return Page(
            members=[
                _member(
                    payload,
                    url,
                    f"disclosure/card:{i}",
                    _text(row),
                    "Mitglied",
                    "nw:05:lwl:landschaftsversammlung",
                    "Landschaftsversammlung Westfalen-Lippe",
                )
                for i, row in enumerate(rows)
            ]
        )
    if kind == "rvr-directory":
        captions = main.xpath(f".//figcaption[{_class('media-element__image-caption')}]")
        names = {
            match[1]
            for caption in captions
            if (match := re.search(
                r"(?:[:,]\s*)([A-ZÄÖÜ][\wäöüß.-]+(?: [A-ZÄÖÜ][\wäöüß.-]+){1,3}) "
                r"\(Regionaldirektor\)", _text(caption)
            ))
        }
        if len(names) != 1:
            raise ValueError("RVR named Regionaldirektor caption missing or conflicting")
        return Page(members=[_member(
            payload, url, "leadership/caption:regionaldirektor", next(iter(names)),
            "Regionaldirektor", "nw:05:rvr", "Regionalverband Ruhr",
        )])
    if kind == "lwl-finance":
        # Desktop/mobile copies repeat the same service clause. Reconcile the
        # clauses, excluding biographies and contacts from the emitted fields.
        clauses = {
            match[0]
            for paragraph in main.xpath(".//p")
            if (match := re.match(
                r"Seit dem \d{1,2}\. \w+ \d{4} ist "
                r"(?P<name>(?:Dr\. )?[A-ZÄÖÜ][\wäöüß.-]+"
                r"(?: [A-ZÄÖÜ][\wäöüß.-]+){1,2}) "
                r"Erster Landesrat und Kämmerer des Landschaftsverbandes Westfalen-Lippe "
                r"sowie Dezernent für Finanzen und Personal\.", _text(paragraph)
            ))
        }
        if len(clauses) != 1:
            raise ValueError("LWL finance dated office clause missing or conflicting")
        clause = next(iter(clauses))
        name = clause.split(" ist ", 1)[1].split(" Erster Landesrat", 1)[0]
        start, precision = _date(clause)
        return Page(members=[
            _member(payload, url, f"finance/role:{index}", name, role,
                    "nw:05:lwl", "Landschaftsverband Westfalen-Lippe",
                    start=start, precision=precision)
            for index, role in enumerate((
                "Erster Landesrat", "Kämmerer", "Dezernent für Finanzen und Personal",
            ))
        ])
    if kind == "lvr-directory":
        rows = main.xpath(f".//h3[{_class('teaser__heading')}]")
        items = []
        for row in rows:
            heading = _text(row)
            number = re.match(r"Dezernat (\d) [–-]", heading)
            if not number:
                continue
            parents = row.xpath("ancestor::a[@href][1]")
            parent = parents[0] if parents else row.getparent()
            # Heading and biography are adjacent source fields. Flattening the
            # card joins department-title words onto the person's name.
            paragraphs = parent.xpath(".//p")
            text = " ".join(_text(paragraph) for paragraph in paragraphs)
            name_match = re.search(
                r"(?:Dr\. )?[A-ZÄÖÜ][\wäöüß.-]+(?: [A-ZÄÖÜ][\wäöüß.-]+){1,2}(?= ist | übernimmt )",
                text,
            )
            if not name_match:
                raise ValueError("LVR department incumbent missing")
            role = "kommissarische Leitung" if "kommissarische Leitung" in text else heading
            items.append(
                _member(
                    payload,
                    url,
                    f"department:{number[1]}",
                    name_match[0],
                    role,
                    f"nw:05:lvr:dezernat:{number[1]}",
                    heading,
                )
            )
        if not items:
            raise ValueError("LVR department cards missing")
        return Page(members=items)
    if kind == "lwl-directory":
        items = []
        heads = main.xpath(".//h3")
        for h in heads:
            if "Georg Lunemann" in _text(h):
                start, precision = _date(_text(main))
                items.append(
                    _member(
                        payload,
                        url,
                        "director",
                        _text(h),
                        "Direktor",
                        "nw:05:lwl",
                        "Landschaftsverband Westfalen-Lippe",
                        start=start,
                        precision=precision,
                    )
                )
                break
        for i, row in enumerate(main.xpath(f".//h2[{_class('card-title')}]")):
            text = _text(row)
            role_prefixes = (
                "LWL-Dezernent Finanzen und Personal",
                "LWL-Dezernentin für IT, Digitalisierung und Nachhaltigkeit",
                "LWL-Sozialdezernent",
                "LWL-Krankenhaus-dezernent",
                "LWL-Maßregel-vollzugsdezernent",
                "LWL-Schul- und Jugenddezernentin",
                "LWL-Kulturdezernentin",
                "LWL-Dezernent für den LWL-Bau- und Liegenschaftsbetrieb",
            )
            selected_role = next((r for r in role_prefixes if text.startswith(r + " ")), None)
            if selected_role is None:
                raise ValueError("LWL department role/name changed")
            role = selected_role
            name = text[len(role) + 1 :]
            if not re.fullmatch(
                r"(?:Dr\. )?[A-ZÄÖÜ][\wäöüß.-]+(?: [A-ZÄÖÜ][\wäöüß.-]+){1,2}", name
            ):
                raise ValueError("LWL department name changed")
            role_key = hashlib.sha256(role.encode()).hexdigest()[:16]
            items.append(
                _member(
                    payload,
                    url,
                    f"department:{i}",
                    name,
                    role,
                    f"nw:05:lwl:dezernat:{role_key}",
                    role,
                )
            )
        if not items:
            raise ValueError("LWL named executive cards missing")
        return Page(members=items)
    raise ValueError(f"unsupported regional page kind: {kind}")
