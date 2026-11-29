"""BE-60 contracts: one person can hold independent, source-dated offices."""

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest
from pydantic import ValidationError

from limes.errors import SourceParseError
from limes.graph.loader import validate_entity_properties
from limes.ontology.registry import load_ontology
from limes.ontology.validator import validate_assertions
from limes.public_offices.catalogue import Scope
from limes.public_offices.models import Member, Snapshot
from limes.sources.public_offices import PublicOfficesAdapter
from limes.types import RawRecord

NOW = datetime(2026, 11, 28, tzinfo=UTC)
ADAPTER = PublicOfficesAdapter(Scope("test-city", "Teststadt", "https://example.org/body"))


def member(membership="membership/1", body="body/council", **changes):
    return Member.model_validate({
        "external_id": "person/7", "name": "Alex Muster",
        "profile_url": "https://example.org/person/7", "locator": "$.data[0]",
        "membership_id": membership, "body_id": body, "body_name": body,
        "term": "2025-2030", "role": "Mitglied", "evidence_hash": "a" * 64,
        "evidence_url": "https://example.org/body", **changes,
    })


def normalize(rows, historical=()):
    snapshot = Snapshot(
        scope="test-city", observed_at=NOW, members=list(rows),
        historical_members=list(historical),
        expected_ids=[row.membership_id for row in rows], consistent=True, pages=[],
    )
    raw = RawRecord(payload=snapshot.model_dump_json().encode(),
                    content_type="application/json", source_url="https://example.org/body",
                    fetched_at=NOW)
    return ADAPTER.normalize(raw)


def test_one_person_in_two_bodies_retains_both_offices_and_memberships():
    result = normalize([member(), member("membership/2", "body/committee")])
    assert len({e.entity_id for e in result.entities if e.type == "Person"}) == 1
    offices = [e for e in result.entities if e.type == "Office"]
    memberships = [e for e in result.entities if e.type == "RosterMembership"]
    assert len({e.entity_id for e in offices}) == 2
    assert len({e.entity_id for e in memberships}) == 2
    assert {e.properties["membership_key"] for e in memberships} == {
        "membership/1", "membership/2",
    }
    assert {e.properties["institution_id"] for e in offices} == {"body/council", "body/committee"}
    assert {e.properties["term"] for e in offices} == {"2025-2030"}
    ontology = load_ontology(Path("ontology/ontology.yaml"))
    validate_entity_properties(result.entities, ontology)
    _, rejected = validate_assertions(result.assertions, ontology)
    assert not rejected
    assert len({a.object.entity_id for a in result.assertions if a.relation == "OFFICE_AT"}) == 2


def test_historical_episodes_keep_service_gap_and_do_not_assert_service_today():
    first = member(service_start=datetime(2020, 11, 1, tzinfo=UTC),
                   service_end=datetime(2022, 1, 1, tzinfo=UTC), term="2020-2025")
    second = member("membership/2", service_start=datetime(2023, 1, 1, tzinfo=UTC),
                    service_end=datetime(2025, 11, 1, tzinfo=UTC), term="2020-2025")
    current = member("membership/3", body="body/executive", role="Beigeordnete")
    result = normalize([current], [first, second])
    history = [e for e in result.entities
               if e.type == "RosterMembership" and not e.properties["is_current"]]
    assert len({e.entity_id for e in history}) == 2
    holds = [a for a in result.assertions if a.relation == "HOLDS_OFFICE"
             and a.provenance.validity_basis == "source_service_date"]
    assert {(a.validity.valid_from, a.validity.valid_to) for a in holds} == {
        (datetime(2020, 11, 1, tzinfo=UTC), datetime(2022, 1, 1, tzinfo=UTC)),
        (datetime(2023, 1, 1, tzinfo=UTC), datetime(2025, 11, 1, tzinfo=UTC)),
    }
    assert all(a.validity.recorded_at == NOW for a in holds)
    assert not any(a.validity.valid_to is None for a in holds)


def test_duplicate_membership_cannot_certify_two_distinct_offices():
    with pytest.raises(SourceParseError, match="duplicate|reconcile"):
        normalize([member(), member(body="body/committee")])


def test_unknown_historical_service_dates_remain_observation_evidence():
    result = normalize([member("membership/current")], [member("membership/past", term="2020")])
    history = [a for a in result.assertions if a.relation == "PARTICIPATED_IN_TERM"]
    assert history
    assert all(a.validity.valid_from == NOW for a in history)
    assert all(a.provenance.validity_basis == "roster_observation" for a in history)
    members = [e for e in result.entities if e.type == "RosterMembership"]
    assert {e.properties["term"] for e in members} == {"2020", "2025-2030"}
    assert all(e.properties["service_start"] is None for e in members)
    assert next(e for e in members if not e.properties["is_current"]).properties[
        "time_basis"
    ] == "historical_roster_observation"
    assert json.loads(next(e.properties["expected_ids"] for e in result.entities
                           if e.type == "RosterSnapshot")) == ["membership/current"]


@pytest.mark.parametrize("changes", [
    {"body_id": None}, {"body_name": None},
    {"service_start": datetime(2025, 1, 1)},
    {"service_start": datetime(2025, 1, 1, tzinfo=UTC),
     "service_end": datetime(2024, 1, 1, tzinfo=UTC)},
])
def test_episode_requires_named_body_and_unambiguous_nonempty_interval(changes):
    with pytest.raises(ValidationError):
        member(**changes)


def test_same_episode_cannot_be_both_historical_and_current():
    with pytest.raises(SourceParseError, match="duplicate"):
        normalize([member()], [member()])


def test_committee_group_is_attached_to_its_council_not_to_each_committee():
    rows = [member("m/1", "committee/1", group="Fraktion A",
                   group_body_id="council", group_body_name="Rat"),
            member("m/2", "committee/2", group="Fraktion A",
                   group_body_id="council", group_body_name="Rat")]
    result = normalize(rows)
    groups = {e.entity_id for e in result.entities if e.type == "ParliamentaryGroup"}
    assert len(groups) == 1
    targets = {a.object.label for a in result.assertions if a.relation == "GROUP_AT"}
    assert targets == {"Rat"}


def test_observation_identity_is_never_reported_as_persistently_identified():
    result = normalize([member(identity_basis="source_observation")])
    membership = next(e for e in result.entities if e.type == "RosterMembership")
    assert membership.properties["identity_status"] == "candidate_review_required"


def test_council_service_start_does_not_backdate_observed_group_membership():
    started = datetime(2020, 11, 1, tzinfo=UTC)
    result = normalize([member(group="Neue Fraktion", service_start=started)])
    office = next(a for a in result.assertions if a.relation == "HOLDS_OFFICE")
    group = next(a for a in result.assertions if a.relation == "MEMBER_OF_GROUP")
    assert office.validity.valid_from == started
    assert group.validity.valid_from == NOW
    assert group.provenance.validity_basis == "roster_observation"


@pytest.mark.parametrize("historical", [False, True])
def test_explicit_group_episode_retains_dates_without_fabricating_council_office(historical):
    start = datetime(2020 if historical else 2025, 11, 1, tzinfo=UTC)
    end = datetime(2025, 11, 1, tzinfo=UTC) if historical else None
    group = member("m/group", membership_kind="group", group="Fraktion A",
                   group_body_id="body/council", group_body_name="Rat",
                   service_start=start, service_end=end)
    result = (normalize([member("m/current", body="body/committee")], [group])
              if historical else normalize([group]))
    group_relations = [a for a in result.assertions if a.relation == "MEMBER_OF_GROUP"]
    assert len(group_relations) == 1
    assert group_relations[0].validity.valid_from == start
    assert group_relations[0].validity.valid_to == end
    assert group_relations[0].provenance.validity_basis == "source_service_date"
    group_member = next(e for e in result.entities if e.type == "RosterMembership"
                        and e.properties["membership_key"] == "m/group")
    assert group_member.properties["office_id"] is None
    assert group_member.properties["membership_kind"] == "group"
    assert not any(a.subject.entity_id == group_member.entity_id and a.relation == "ROSTER_OFFICE"
                   for a in result.assertions)
    assert not any(a.relation == "HOLDS_OFFICE" and a.validity.valid_from == start
                   for a in result.assertions)


def test_historical_source_contradiction_remains_an_ingestion_error():
    previous = member("m/past", term="2020-2025", conflicts=["Contradictory source role"])
    assert normalize([member()], [previous]).errors == 1
