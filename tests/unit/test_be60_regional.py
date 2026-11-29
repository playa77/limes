"""Constructed format fixtures; real captured-source qualification stays in work/be60."""

import json
from datetime import UTC, datetime

import pytest

from limes.public_offices.regional_parsing import parse_regional_page

OBSERVED = datetime(2026, 11, 28, tzinfo=UTC)


def parse(kind, text, url="https://www.land.nrw/landeskabinett/example"):
    return parse_regional_page(kind, text.encode(), url, OBSERVED)


def test_profile_retains_multiple_roles_and_precise_source_dates():
    page = parse(
        "govt-profile",
        """<main> <h1>Mona Neubaur</h1>
    <div class="text-image-header-event__subline"> <h2>Ministerin für Wirtschaft,
Industrie, Klimaschutz und Energie des Landes Nordrhein-Westfalen</h2> </div>
    <div class="text-image-header-event__intro"> <p>Seit dem 29. Juni 2022 ist Mona
Neubaur Ministerin.</p> </div>
    <div class="basic-page-template__column--preface"> <p>Seit dem 29. Juni 2022 ist sie
Ministerin und stellvertretende Ministerpräsidentin.</p> </div> </main>""",
    )
    assert len(page.members) == 2
    assert len({m.membership_id for m in page.members}) == 2
    assert {m.external_id for m in page.members} == {"https://www.land.nrw/landeskabinett/example"}
    assert all(m.service_start == datetime(2022, 6, 29, tzinfo=UTC) for m in page.members)
    assert page.expected_count is None


def test_directory_follows_only_actual_profile_links_not_photo_or_news():
    page = parse(
        "govt-directory",
        """<main> <article class="content-teaser"> <a href="/landeskabinett/a">A</a> </article>
    <article class="content-teaser"> <a href="https://evil.test/landeskabinett/b">B</a>
</article>
    <article class="content-teaser"> <a href="/media/123">Photo</a> </article> </main>""",
    )
    assert page.next_urls == ["https://www.land.nrw/landeskabinett/a"]
    assert page.members == []


def test_rp_office_page_identity_is_observation_not_reused_office_url():
    text = (
        "<main><h1>Regierungspräsident</h1><p>Gregor Lange leitet seit März 2026 "
        "als Regierungspräsident die Bezirksregierung Köln.</p></main>"
    )
    member = parse(
        "rp",
        text,
        "https://www.bezreg-koeln.nrw.de/behoerde-und-gremien/behoerdenleitung/regierungspraesident",
    ).members[0]
    assert member.external_id.startswith("observation:")
    assert member.identity_basis == "source_observation"
    assert not member.conflicts
    assert member.name == "Gregor Lange"
    assert member.service_start is None
    assert "seit März 2026 als Regierungspräsident" in member.source_updated_text
    assert member.service_precision == "month"


def test_rvr_preserves_nonvoters_and_provider_person_ids_without_party_inference():
    payload = {
        "id": "VV",
        "name": "Verbandsversammlung",
        "parent_organization": {"id": "RVR", "name": "Regionalverband Ruhr"},
        "factions": [
            {
                "name": "Example faction",
                "members": [
                    {
                        "id": 7,
                        "fullName": "A Example",
                        "pivot": {
                            "funktion": "Vorsitzende",
                            "Stimmberechtigt": "ja",
                            "membership_countable": 1,
                        },
                    },
                    {
                        "id": 8,
                        "fullName": "B Example",
                        "pivot": {
                            "funktion": "Verwaltung",
                            "Stimmberechtigt": "nein",
                            "membership_countable": 0,
                        },
                    },
                ],
            }
        ],
    }
    page = parse(
        "rvr-json",
        json.dumps(payload),
        "https://ruhrparlament.de/api.php?json=true&id=committees&action=get&committee_id=VV",
    )
    assert len(page.members) == 2
    assert page.members[0].external_id != page.members[1].external_id
    assert page.members[0].group_body_id == page.members[0].body_id
    assert page.members[0].party is None
    assert page.members[0].mandate_kind == "voting"
    assert page.members[1].mandate_kind == "non-voting"
    assert page.expected_count is None
    assert all(m.service_start is None for m in page.members)


def test_lvr_reads_rows_outside_tbody_and_retains_source_mismatch():
    page = parse(
        "lvr-assembly",
        """<main> <table class="table-details"> <tr> <td>Anzahl Mitglieder: 3, alle
stimmberechtigt.</td> </tr> </table>
    <table id="table_mitglieder"> <tbody> <tr> <th class="column-fraktion">Group
(2)</th> <td class="column-gesamteBezeichnung"> <a href="/personen/?__=a">Example, A</a>
</td> <td class="column-funktion">Mitglied</td> </tr> </tbody>
    <tr> <td class="column-gesamteBezeichnung"> <a href="/personen/?__=b">Example, B</a>
</td> <td class="column-funktion">Vorsitzende</td> </tr> </table> </main>""",
        "https://lavema.lvr.de/gremien/?__=assembly",
    )
    assert len(page.members) == 2
    assert page.expected_count == 3
    assert page.members[1].group == "Group (2)"
    assert len({m.membership_id for m in page.members}) == 2


def test_unlinked_lwl_names_stay_distinct_observations_and_unknown_dates():
    page = parse(
        "lwl-disclosure",
        """<main> <h2>Angaben der Mitglieder der LWL-Landschaftsversammlung</h2>
    <div class="quick-link-element"> <h2 class="text"
data-component-part="quicklink-link-text">Same Name</h2> </div>
    <div class="quick-link-element"> <h2 class="text"
data-component-part="quicklink-link-text">Same Name</h2> </div> </main>""",
        "https://www.politik.lwl.org/de/landschaftsversammlung/korruptionsbekampfung/mitglieder-der-lwl-landschaftsversammlung/",
    )
    assert len(page.members) == 2
    assert len({m.external_id for m in page.members}) == 2
    assert all(m.identity_basis == "source_observation" and m.service_start is None
               and not m.conflicts for m in page.members)
    assert page.expected_count is None


def test_lvr_directory_preserves_acting_secondary_role():
    page = parse(
        "lvr-directory",
        """<main> <a href="/lvr/ueber-uns/organisation/1-personal/"> <h3
class="teaser__heading">Dezernat 1 – Personal</h3> <p>Marc Janich ist der
Personaldezernent des LVR.</p> </a>
    <a href="/lvr/ueber-uns/organisation/6-digital/"> <h3
class="teaser__heading">Dezernat 6 – Digitalisierung</h3> <p>Marc Janich übernimmt die
kommissarische Leitung. Die Stelle ist vakant.</p> </a> </main>""",
        "https://www.lvr.de/lvr/ueber-uns/organisation/so-sind-wir-organisiert/",
    )
    assert len(page.members) == 2
    assert len({m.body_id for m in page.members}) == 2
    assert "kommissarisch" in page.members[1].role
    assert all(m.identity_basis == "source_observation" and not m.conflicts for m in page.members)


def test_lwl_directory_only_named_department_cards():
    page = parse(
        "lwl-directory",
        """<main> <h2>Der Direktor des Landschaftsverbandes Westfalen-Lippe (LWL)</h2> <h3>Dr.
Georg Lunemann</h3> <p>Dr. Georg Lunemann ist seit dem 1. Juli 2022 Direktor.</p>
    <h2 class="card-title">LWL-Dezernent Finanzen und Personal Patrick Bürger</h2> <h2
class="panel-title">Organigramm</h2> </main>""",
        "https://www2.lwl.org/de/LWL/portal/der-lwl-im-ueberblick/organisationsstruktur/",
    )
    assert len(page.members) == 2
    assert page.members[0].service_start == datetime(2022, 7, 1, tzinfo=UTC)
    assert page.members[1].name == "Patrick Bürger"
    assert page.members[1].service_start is None


@pytest.mark.parametrize(
    "kind,payload",
    [
        ("unknown", "<main/>"),
        ("lvr-assembly", "<main/>"),
        ("lwl-disclosure", "<main>Making sure you are not a bot</main>"),
        ("rvr-json", '{"id":"OTHER"}'),
    ],
)
def test_changed_or_unqualified_layout_fails_visibly(kind, payload):
    with pytest.raises(ValueError):
        parse(kind, payload)


def test_lwl_three_part_name_does_not_become_part_of_office():
    page = parse(
        "lwl-directory",
        '<main><h2 class="card-title">LWL-Sozialdezernent Takis Mehmet Ali</h2></main>',
    )
    assert page.members[0].name == "Takis Mehmet Ali"
    assert page.members[0].role == "LWL-Sozialdezernent"


@pytest.mark.parametrize(
    "heading,paragraph,expected",
    [
        (
            "Regierungspräsident",
            "Regierungspräsident Gregor Lange leitet seit März 2026 "
            "als Regierungspräsident die Bezirksregierung Köln.",
            "Gregor Lange",
        ),
        (
            "Regierungspräsident Andreas Bothe",
            "Andreas Bothe leitet seit September 2022 als Regierungspräsident "
            "die Bezirksregierung Münster.",
            "Andreas Bothe",
        ),
    ],
)
def test_rp_extracts_name_from_incumbent_paragraph_not_duplicate_heading(
    heading, paragraph, expected
):
    page = parse(
        "rp",
        f"<main><h1>{heading}</h1><p>{paragraph}</p></main>",
        "https://www.brms.nrw.de/bezirksregierung/behoerdenleitung/regierungspraesident",
    )
    assert page.members[0].name == expected


def test_state_minister_secondary_chief_role_is_separate_office():
    page = parse(
        "govt-profile",
        """<main> <h1>Example Minister</h1> <div class="text-image-header-event__subline">
<h2>Minister für Bundes- und Europaangelegenheiten, Internationales sowie Medien und
Chef der Staatskanzlei</h2> </div> <div class="text-image-header-event__intro">Seit dem
29. Juni 2022 ist Example Minister Minister und Chef der Staatskanzlei.</div> </main>""",
    )
    assert {m.role for m in page.members} == {
        "Minister für Bundes- und Europaangelegenheiten, Internationales sowie Medien",
        "Chef der Staatskanzlei",
    }
    assert {m.body_name for m in page.members} == {"Staatskanzlei Nordrhein-Westfalen"}


def test_observation_identity_is_explicit_in_wire_model():
    page = parse(
        "lwl-disclosure",
        """<main><div class="quick-link-element">
    <h2 class="text" data-component-part="quicklink-link-text">Example Person</h2>
    </div></main>""",
    )
    assert page.members[0].identity_basis == "source_observation"


@pytest.mark.parametrize("bad_id", [None, "", {}, "7/../../admin"])
def test_rvr_malformed_explicit_provider_id_fails_closed(bad_id):
    payload = {
        "id": "VV",
        "name": "Verbandsversammlung",
        "parent_organization": {"id": "RVR"},
        "factions": [
            {
                "name": "Example",
                "members": [
                    {
                        "id": bad_id,
                        "fullName": "Example Person",
                        "pivot": {"funktion": "Mitglied", "Stimmberechtigt": "ja"},
                    }
                ],
            }
        ],
    }
    with pytest.raises(ValueError):
        parse("rvr-json", json.dumps(payload))


def test_rp_leadership_card_does_not_freeze_a_named_incumbent():
    page = parse(
        "rp",
        "<main><h2>Behördenleitung</h2><h3>Example Person</h3><p>seit 2025</p></main>",
        "https://www.brd.nrw.de/Ueber-uns/Behoerdenleitung",
    )
    assert page.members[0].name == "Example Person"
    assert page.members[0].service_precision == "year"
    assert page.members[0].service_start is None
    assert page.members[0].source_updated_text == "seit 2025"


def test_coarse_profile_date_retains_source_clause_without_inventing_day():
    page = parse("govt-profile", """<main><h1>Example Person</h1>
    <div class="text-image-header-event__subline"><h2>Staatssekretär im Ministerium
    der Finanzen</h2></div>
    <div class="text-image-header-event__intro">Example Person ist seit Juni 2022
    Staatssekretär im Ministerium der Finanzen.</div></main>""")
    member = page.members[0]
    assert member.service_start is None
    assert member.service_precision == "month"
    assert member.source_updated_text == (
        "seit Juni 2022 Staatssekretär im Ministerium der Finanzen."
    )
    assert member.service_evidence[0]["precision"] == "month"
    assert member.service_evidence[0]["text"] == member.source_updated_text


# Source excerpts catch boundary errors that constructed format fixtures missed.
def regional_fixture(name):
    from pathlib import Path

    return (Path(__file__).parents[1] / "fixtures/public_offices/be60_regional" / name).read_text()


def test_actual_lvr_executive_cards_do_not_join_heading_to_person_name():
    page = parse("lvr-directory", regional_fixture("lvr-executive.html"),
                 "https://www.lvr.de/lvr/ueber-uns/organisation/so-sind-wir-organisiert/")
    assert [m.name for m in page.members] == [
        "Reiner Limbach", "Marc Janich", "Tilman Hillringhaus", "Nina Herrling",
        "Knut Dannat", "Dr. Alexandra Schwarz", "Marc Janich", "Dirk Rist",
        "Martina Wenzel-Jankowski", "Dr. Corinna Franz",
    ]
    assert all(m.identity_basis == "source_observation" for m in page.members)


def test_actual_rvr_leadership_caption_is_observation_without_photo_date_inference():
    page = parse("rvr-directory", regional_fixture("rvr-executive.html"),
                 "https://www.rvr.ruhr/politik-regionalverband/ueber-uns/start-organisation/")
    assert len(page.members) == 1
    member = page.members[0]
    assert (member.name, member.role) == ("Garrelt Duin", "Regionaldirektor")
    assert member.service_start is None
    assert member.identity_basis == "source_observation"
    assert member.identity_basis == "source_observation"
    assert not member.conflicts


def test_actual_lwl_finance_profile_preserves_separate_dated_offices_without_contacts():
    page = parse("lwl-finance", regional_fixture("lwl-finance.html"),
                 "https://www2.lwl.org/de/LWL/portal/der-lwl-im-ueberblick/organisationsstruktur/finanzen-und-personal/")
    assert {m.role for m in page.members} == {
        "Erster Landesrat", "Kämmerer", "Dezernent für Finanzen und Personal",
    }
    assert {m.name for m in page.members} == {"Patrick Bürger"}
    assert all(m.service_start == datetime(2026, 9, 1, tzinfo=UTC) for m in page.members)
    assert len({m.membership_id for m in page.members}) == 3
    assert all(m.identity_basis == "source_observation" for m in page.members)
    assert "Kontakt" not in page.model_dump_json()
