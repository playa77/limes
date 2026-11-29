"""Constructed protocol examples, based on qualified public table structures."""

from datetime import UTC, datetime

import pytest

from limes.errors import SourceParseError
from limes.public_offices.council_parsing import discover_council_links, parse_council_page

OBS = datetime(2026, 11, 28, tzinfo=UTC)
URL = "https://official.example/public/gr020?GRLFDNR=26"
ALLRIS = """<html>
<meta charset="utf-8">
<label class="dateLabel">2 Mitglieder am</label>
<input type="date" name="panelHeading:dateTextField" value="2020-12-01">
<table class="dataTable">
<thead>
<tr>
<th>Name</th>
<th>Art der Mitarbeit</th>
<th>Herkunft</th>
<th>seit</th>
<th>bis</th>
</tr>
</thead>
<tbody>
<tr>
<td>
<a href="./kp020?KPLFDNR=8">Änne Beispiel</a>
</td>
<td>Mitglied</td>
<td>Grüne Fraktion</td>
<td>01.11.2020</td>
<td>31.10.2025</td>
</tr>
<tr>
<td>
<a href="./kp020?KPLFDNR=8">Änne Beispiel</a>
</td>
<td>Vorsitz</td>
<td>Grüne Fraktion</td>
<td>01.12.2020</td>
<td>
</td>
</tr>
</tbody>
</table>
</html>"""
SESSION = """<html>
<meta charset="utf-8">
<table class="smc-table">
<tr>
<td class="pename">
<a href="pe0051.asp?__kpenr=804&amp;__chist=1">Beispiel, Änne</a>
</td>
<td data-label="Mitgliedschaft">Grüne</td>
<td data-label="Mitgliedschaft" class="smc-table-cell-block-991">Grüne Mitglied</td>
<td data-label="Mitarbeit">Mitglied</td>
<td data-label="Beginn">
</td>
<td data-label="Ende">31.10.2025</td>
<td data-label="Beginn Ende">bis31.10.2025</td>
</tr>
</table>
</html>"""


def parse(kind: str, text: str, **kwargs: object):  # type: ignore[no-untyped-def]
    return parse_council_page(
        kind, text.encode(), URL, OBS, body_id="nrw:body", body_name="Amtlicher Kreistag", **kwargs
    )


def test_allris_preserves_two_offices_and_historical_service_intervals():
    page = parse("allris", ALLRIS, term="2020–2025")
    assert not page.members
    assert len(page.historical_members) == 2
    first, chair = page.historical_members
    assert (
        first.external_id == chair.external_id == "https://official.example/public/kp020?KPLFDNR=8"
    )
    assert first.membership_id != chair.membership_id
    assert first.service_end == datetime(2025, 11, 1, tzinfo=UTC)
    assert first.group == "Grüne Fraktion" and first.party is None
    assert first.name == "Änne Beispiel"
    assert page.expected_count == 2


def test_sessionnet_uses_person_identity_ignoring_history_and_does_not_invent_start():
    page = parse(
        "sessionnet", SESSION, term="2020–2025", roster_as_of=datetime(2021, 1, 1, tzinfo=UTC)
    )
    member = page.historical_members[0]
    assert member.external_id == "https://official.example/public/pe0051.asp?__kpenr=804"
    assert member.service_start is None
    assert member.service_end == datetime(2025, 11, 1, tzinfo=UTC)
    assert member.party is None and member.group == "Grüne"
    assert page.expected_count is None


@pytest.mark.parametrize(
    "text",
    [
        ALLRIS.replace("01.11.2020", "31.02.2020"),
        ALLRIS.replace("?KPLFDNR=8", "?other=8"),
        ALLRIS.replace("Änne Beispiel", ""),
    ],
)
def test_required_malformed_date_identity_or_name_fails(text):
    with pytest.raises(SourceParseError):
        parse("allris", text)


def test_historical_unknown_dates_do_not_become_current_and_no_contacts_leak():
    text = SESSION.replace("31.10.2025", "").replace(
        "</td></tr>", "<span hidden>secret@example.test</span></td></tr>"
    )
    page = parse("sessionnet", text, roster_as_of=datetime(2020, 12, 1, tzinfo=UTC))
    assert not page.members and len(page.historical_members) == 1
    assert "secret@" not in page.model_dump_json()


def test_discovery_only_follows_actual_public_roster_and_term_links():
    raw = b"""<a href="gr0040.asp">Gremien</a><a href="kp0040.asp?__kgrnr=1&amp;__cwpnr=7">2020</a>
    <a href="si0040.asp">Sitzungen</a><a href="/gi/kp0040.asp">Privat</a>
    <a href="https://evil.example/kp0040.asp">Extern</a><a href="pe0051.asp?__kpenr=1">Person</a>"""
    assert discover_council_links("sessionnet", raw, URL) == [
        "https://official.example/public/gr0040.asp",
        "https://official.example/public/kp0040.asp?__kgrnr=1&__cwpnr=7",
    ]


def test_unlinked_member_is_observation_scoped_candidate_without_name_merge():
    text = SESSION.replace('<a href="pe0051.asp?__kpenr=804&amp;__chist=1">', "").replace(
        "</a>", ""
    )
    first = parse("sessionnet", text).historical_members[0]
    second = parse("sessionnet", text + "<!--changed-->").historical_members[0]
    assert first.external_id.startswith("observation:")
    assert first.external_id != second.external_id
    assert first.conflicts


def test_allris_optional_checkbox_column_is_not_a_person_or_contact():
    text = ALLRIS.replace("<tr><td>", '<tr><td class="groupselectorcheck"></td><td>')
    assert len(parse("allris", text).historical_members) == 2


def test_sessionnet_optional_date_columns_unknown_and_fraktion_label_supported():
    text = SESSION.replace('data-label="Mitgliedschaft"', 'data-label="Fraktion"')
    text = text.replace('<td data-label="Beginn"></td>', "")
    text = text.replace('<td data-label="Ende">31.10.2025</td>', "")
    page = parse("sessionnet", text, roster_as_of=datetime(2020, 12, 1, tzinfo=UTC))
    member = page.historical_members[0]
    assert member.service_start is None and member.service_end is None
    assert member.group == "Grüne"


def test_candidate_basis_and_explicit_parent_group_context_survive():
    text = SESSION.replace('<a href="pe0051.asp?__kpenr=804&amp;__chist=1">', "").replace(
        "</a>", ""
    )
    page = parse("sessionnet", text, group_body_id="nrw:council", group_body_name="Kreistag")
    member = page.historical_members[0]
    assert member.identity_basis == "source_observation"
    assert member.group_body_id == "nrw:council"


def test_published_count_mismatch_remains_visible_without_parser_recount():
    page = parse("allris", ALLRIS.replace("2 Mitglieder", "3 Mitglieder"))
    assert page.expected_count == 3
    assert len(page.historical_members) == 2


def test_declared_legacy_charset_and_reentry_episode_survive():
    text = SESSION.replace('charset="utf-8"', 'charset="iso-8859-1"')
    page = parse_council_page(
        "sessionnet", text.encode("iso-8859-1"), URL, OBS, body_id="body", body_name="Kreistag"
    )
    assert page.historical_members[0].name == "Beispiel, Änne"


def test_qualified_actual_historical_tables_retain_all_source_rows():
    from pathlib import Path

    fixtures = Path(__file__).parents[1] / "fixtures/public_offices/be60_council"
    for filename, kind, url, expected, unresolved in [
        (
            "aachen_2020.html",
            "allris",
            "https://gremieninfo.staedteregion-aachen.de/public/gr020",
            73,
            1,
        ),
        (
            "coesfeld_2020.html",
            "sessionnet",
            "https://kreistagsinfo.kreis-coesfeld.de/bi/kp0040.asp",
            69,
            25,
        ),
    ]:
        page = parse_council_page(
            kind,
            (fixtures / filename).read_bytes(),
            url,
            OBS,
            body_id="qualified:council",
            body_name="Official council",
            term="2020–2025",
        )
        assert not page.members
        assert len(page.historical_members) == expected
        assert (
            sum(m.identity_basis == "source_observation" for m in page.historical_members)
            == unresolved
        )


@pytest.mark.parametrize(
    ("filename", "url", "term", "expected", "group", "unresolved"),
    [
        (
            "bielefeld_2025.html",
            "https://anwendungen.bielefeld.de/bi/kp0040.asp",
            "2025–2030",
            90,
            None,
            2,
        ),
        (
            "bielefeld_2020.html",
            "https://anwendungen.bielefeld.de/bi/kp0040.asp",
            "2020–2025",
            124,
            None,
            40,
        ),
        (
            "neuss_2025.html",
            "https://ris-neuss.itk-rheinland.de/sessionnetneubi/kp0040.asp",
            "2025–2030",
            65,
            "CDU",
            0,
        ),
        (
            "neuss_2020.html",
            "https://ris-neuss.itk-rheinland.de/sessionnetneubi/kp0040.asp",
            "2020–2025",
            39,
            "CDU",
            0,
        ),
    ],
)
def test_actual_city_sessionnet_variants_preserve_episode_rows(
    filename, url, term, expected, group, unresolved
):
    from pathlib import Path

    fixture = Path(__file__).parents[1] / "fixtures/public_offices/be60_council" / filename
    page = parse_council_page(
        "sessionnet",
        fixture.read_bytes(),
        url,
        OBS,
        body_id="qualified:council",
        body_name="Official council",
        term=term,
    )
    members = page.members + page.historical_members
    assert len(members) == expected
    assert sum(m.identity_basis == "source_observation" for m in members) == unresolved
    assert all(m.party is None for m in members)
    if group is None:
        # Source section headings mix chair/function and faction categories;
        # a heading is not safe evidence of the member's faction.
        assert all(m.group is None for m in members)
    else:
        assert any(m.group == group for m in members)
    if term == "2020–2025":
        assert not page.members


def test_sessionnet_missing_declared_group_column_still_fails():
    text = SESSION.replace('<td data-label="Mitgliedschaft">Grüne</td>', "")
    text = text.replace(
        '<td data-label="Mitgliedschaft" class="smc-table-cell-block-991">Grüne Mitglied</td>', ""
    )
    with pytest.raises(SourceParseError, match="column missing"):
        parse("sessionnet", text)


def test_grouped_sessionnet_with_declared_but_missing_group_cells_fails():
    from pathlib import Path

    fixture = Path(__file__).parents[1] / "fixtures/public_offices/be60_council/bielefeld_2025.html"
    raw = fixture.read_bytes().replace(
        b'<th class="amname">Art der Mitarbeit</th>',
        b'<th class="amname">Art der Mitarbeit</th><th class="pepartei">Fraktion</th>',
    )
    with pytest.raises(SourceParseError, match="group column missing"):
        parse_council_page(
            "sessionnet",
            raw,
            "https://anwendungen.bielefeld.de/bi/kp0040.asp",
            OBS,
            body_id="body",
            body_name="Rat",
        )


@pytest.mark.parametrize(
    ("filename", "term", "expected"),
    [
        ("rhein_kreis_neuss_term1.html", "XVIII", 79),
        ("rhein_kreis_neuss_term2.html", "XVII", 44),
    ],
)
def test_actual_kreis_pelink_layout_preserves_source_term_without_year_inference(
    filename, term, expected
):
    from pathlib import Path

    fixture = Path(__file__).parents[1] / "fixtures/public_offices/be60_council" / filename
    page = parse_council_page(
        "sessionnet",
        fixture.read_bytes(),
        "https://session.rhein-kreis-neuss.de/bi/kp0040.asp",
        OBS,
        body_id="kreis:council",
        body_name="Kreistag",
        term=term,
    )
    members = page.members + page.historical_members
    assert len(members) == expected
    assert all(m.term == term for m in members)
    assert all(m.identity_basis == "source_identifier" for m in members)
    assert any(m.group == "CDU" for m in members)
