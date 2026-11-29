"""Constructed protocol fixtures test semantics, not full provider completeness."""

import json
from copy import deepcopy
from datetime import UTC, datetime

import pytest

from limes.errors import SourceParseError
from limes.public_offices import oparl
from limes.public_offices.catalogue import Scope
from limes.sources.public_offices import PublicOfficesAdapter
from limes.types import RawRecord

BASE = "https://council.example/body/1"


def obj(kind, suffix, **fields):
    return {"id": BASE + suffix, "type": "https://schema.oparl.org/1.1/" + kind, **fields}


def fixture():
    body = obj("Body", "", name="Example municipality")
    person = obj("Person", "/p/1", name="Same Name", body=BASE)
    council = obj("Organization", "/o/1", name="Rat", body=BASE)
    committee = obj("Organization", "/o/2", name="Finanzausschuss", body=BASE)
    group = obj("Organization", "/o/3", name="Example Fraktion", body=BASE)
    past = obj(
        "LegislativeTerm",
        "/t/2020",
        body=BASE,
        name="2020 council term",
        startDate="2020-11-01",
        endDate="2025-10-31",
    )
    now = obj(
        "LegislativeTerm",
        "/t/2025",
        body=BASE,
        name="2025 council term",
        startDate="2025-11-01",
        endDate="2030-10-31",
    )
    old = obj(
        "Membership",
        "/m/old",
        person=person["id"],
        organization=council["id"],
        role="Mitglied",
        startDate="2020-11-05",
        endDate="2025-10-31",
    )
    new = obj(
        "Membership",
        "/m/new",
        person=person["id"],
        organization=committee["id"],
        role="Vorsitz",
        startDate="2025-11-10",
        onBehalfOf=group["id"],
    )
    return body, {x["id"]: x for x in [person, council, committee, group, past, now, old, new]}


def assemble(body, objects):
    return oparl.assemble_oparl_snapshot(
        "city:05111000",
        body,
        objects,
        datetime(2026, 11, 28, tzinfo=UTC),
        {BASE: {"url": BASE, "hash": "a" * 64}},
        organization_kinds={
            BASE + "/o/1": "council",
            BASE + "/o/2": "committee",
            BASE + "/o/3": "group",
        },
    )


def test_page_preserves_embedded_memberships_and_next_without_claiming_total():
    body, objects = fixture()
    person = deepcopy(objects[BASE + "/p/1"])
    person["membership"] = [objects[BASE + "/m/new"]]
    page = oparl.parse_oparl_page(
        json.dumps({"data": [person], "links": {"next": "?page=2"}}).encode(), BASE + "/people"
    )
    assert page.next_urls == [BASE + "/people?page=2"]
    assert page.total is None
    assert {x["id"] for x in page.objects} == {BASE + "/p/1", BASE + "/m/new"}


def test_episodes_preserve_identity_service_dates_group_and_historical_term():
    body, objects = fixture()
    snapshot = assemble(body, objects)
    current = snapshot.members[0]
    old = snapshot.historical_members[0]
    assert current.external_id == old.external_id == BASE + "/p/1"
    assert current.membership_id != old.membership_id
    assert current.body_id == BASE + "/o/2"
    assert current.role == "Vorsitz"
    assert current.group == "Example Fraktion"
    assert current.party is None
    assert current.service_start == datetime(2025, 11, 10, tzinfo=UTC)
    assert old.service_end == datetime(2025, 11, 1, tzinfo=UTC)
    assert old.service_precision == "day"
    assert old.term == "2020 council term"
    assert current.term == "2025 council term"
    assert not snapshot.consistent
    assert snapshot.expected_count is None


def test_multiple_current_offices_reconcile_through_the_structured_adapter():
    body, objects = fixture()
    extra = obj("Membership", "/m/council", person=BASE + "/p/1",
                organization=BASE + "/o/1", role="Mitglied", startDate="2025-11-10")
    objects[extra["id"]] = extra
    snapshot = assemble(body, objects)
    # Coherence is transport-owned; this test exercises the parser/normalizer
    # boundary after a successful recheck, without making a network request.
    snapshot.consistent = True
    adapter = PublicOfficesAdapter(Scope("city:05111000", "Example municipality", BASE))
    record = RawRecord(payload=snapshot.model_dump_json().encode(),
                       content_type="application/json", source_url=BASE,
                       fetched_at=snapshot.observed_at)
    normalized = adapter.normalize(record)
    assert snapshot.expected_ids == [BASE + "/m/council", BASE + "/m/new"]
    current = [e for e in normalized.entities if e.type == "RosterMembership"
               and e.properties["is_current"]]
    assert len(current) == 2
    assert len({e.properties["person_id"] for e in current}) == 1
    assert len({e.properties["office_id"] for e in current}) == 2


def test_unknown_dates_do_not_inherit_term_boundaries():
    body, objects = fixture()
    del objects[BASE + "/m/new"]["startDate"]
    snapshot = assemble(body, objects)
    assert snapshot.members[0].service_start is None
    assert snapshot.members[0].term is None


@pytest.mark.parametrize(
    "change", ["missing_person", "wrong_body", "bad_date", "missing_group", "unknown_org"]
)
def test_required_reference_or_scope_failure_is_visible(change):
    body, objects = fixture()
    if change == "missing_person":
        del objects[BASE + "/p/1"]
    elif change == "wrong_body":
        objects[BASE + "/p/1"]["body"] = "https://other.example/body/2"
    elif change == "bad_date":
        objects[BASE + "/m/new"]["startDate"] = "2025-13-01"
    elif change == "missing_group":
        del objects[BASE + "/o/3"]
    else:
        objects[BASE + "/m/new"]["organization"] = BASE + "/o/corporate"
    with pytest.raises(SourceParseError):
        assemble(body, objects)


def test_conflicting_duplicate_ids_fail_instead_of_last_writer_winning():
    person = obj("Person", "/p/1", body=BASE, name="First")
    other = {**person, "name": "Second"}
    with pytest.raises(SourceParseError):
        oparl.parse_oparl_page(json.dumps({"data": [person, other]}).encode(), BASE)


@pytest.mark.parametrize(
    "raw",
    [
        b"[]",
        b'{"data":{}}',
        b'{"data":[],"links":{"next":7}}',
        b'{"data":[],"pagination":{"totalElements":true}}',
    ],
)
def test_malformed_protocol_page_fails_closed(raw):
    with pytest.raises(SourceParseError):
        oparl.parse_oparl_page(raw, BASE)


def test_group_only_membership_uses_council_and_never_infers_party():
    body, objects = fixture()
    objects[BASE + "/m/new"]["organization"] = BASE + "/o/3"
    del objects[BASE + "/m/new"]["onBehalfOf"]
    row = assemble(body, objects).members[0]
    assert row.body_id == BASE + "/o/1"
    assert row.membership_kind == "group"
    assert row.group == "Example Fraktion"
    assert row.party is None


def test_embedded_and_linked_membership_use_one_episode_identity():
    body, objects = fixture()
    objects[BASE + "/p/1"]["membership"] = [objects[BASE + "/m/new"], BASE + "/m/old"]
    snapshot = assemble(body, objects)
    assert len(snapshot.members) == len(snapshot.historical_members) == 1


def test_explicit_term_mapping_uses_actual_source_term_dates():
    body, objects = fixture()
    snapshot = oparl.assemble_oparl_snapshot(
        "city:05111000",
        body,
        objects,
        datetime(2026, 11, 28, tzinfo=UTC),
        {},
        organization_kinds={
            BASE + "/o/1": "council",
            BASE + "/o/2": "committee",
            BASE + "/o/3": "group",
        },
        term_ids={BASE + "/t/2020": "2020-2025", BASE + "/t/2025": "2025-2030"},
    )
    assert snapshot.historical_members[0].term == "2020-2025"
    assert snapshot.members[0].term == "2025-2030"


def test_committee_group_links_to_parent_council():
    body, objects = fixture()
    row = assemble(body, objects).members[0]
    assert row.group_body_id == BASE + "/o/1"
    assert row.group_body_name == "Rat"


def test_person_embedded_membership_cannot_silently_point_to_another_person():
    body, objects = fixture()
    other = obj("Person", "/p/2", body=BASE, name="Same Name")
    objects[other["id"]] = other
    objects[BASE + "/p/1"]["membership"] = [BASE + "/m/new"]
    objects[BASE + "/m/new"]["person"] = other["id"]
    with pytest.raises(SourceParseError):
        assemble(body, objects)


def test_deleted_tombstones_need_no_fabricated_type_or_resignation_date():
    tombstone = {"id": BASE + "/o/deleted", "deleted": True, "modified": "2020-01-01T00:00:00Z"}
    page = oparl.parse_oparl_page(json.dumps({"data": [tombstone]}).encode(), BASE)
    assert page.objects == [tombstone]
