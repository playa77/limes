"""Ontology-typed roster observations; current observation is distinct from service dates."""

from __future__ import annotations

import json
from datetime import UTC, datetime

from limes.public_offices.models import Snapshot, claim_conflicts
from limes.sources.base import (
    SourceAdapter,
    hash_entity_id,
    key_entity_id,
    make_assertion,
    payload_hash,
)
from limes.types import Assertion, EntityEndpoint, NormalizedRecord, RawRecord


def normalize_snapshot(
    adapter: SourceAdapter, raw: RawRecord, snapshot: Snapshot
) -> NormalizedRecord:
    scope = snapshot.scope
    snapshot_id = hash_entity_id("roster", scope, payload_hash(raw.payload))
    snapshot_node = EntityEndpoint(
        entity_id=snapshot_id,
        type="RosterSnapshot",
        label=f"{scope}: {snapshot.observed_at.isoformat()}",
        deterministic_key=("snapshot_id", snapshot_id),
        properties={
            "scope": scope,
            "term": snapshot.term,
            "observed_at": snapshot.observed_at,
            "source_id": adapter.source_id,
            "expected_ids": json.dumps(snapshot.expected_ids),
            "expected_count": snapshot.expected_count,
            "check_basis": snapshot.check_basis,
            "consistent": snapshot.consistent,
            "manifest_hash": payload_hash(raw.payload),
            "source_updates": json.dumps(snapshot.source_updates),
        },
    )
    body_key = "DE:" + scope
    body = EntityEndpoint(
        entity_id=key_entity_id(("institution_id", body_key)),
        type="PublicBody",
        label=adapter.name.removesuffix(" — official serving roster"),
        deterministic_key=("institution_id", body_key),
        properties={
            "jurisdiction": "DE" if scope in ("bt", "br") else "DE-" + scope.upper()
        },
    )
    assertions: list[Assertion] = []
    entities = [snapshot_node, body]
    if any(row.membership_id for row in [*snapshot.members, *snapshot.historical_members]):
        snapshot_node.properties["roster_index"] = json.dumps([
            {"key": row.membership_id or row.external_id, "body": row.body_id,
             "term": row.term or snapshot.term, "current": current,
             "institution": row.body_name, "role": row.role,
             "membership_kind": row.membership_kind}
            for source_rows, current in (
                (snapshot.members, True), (snapshot.historical_members, False),
            )
            for row in source_rows
        ], ensure_ascii=False)
        snapshot_node.properties["term_index"] = json.dumps(sorted({
            row.term or snapshot.term
            for row in [*snapshot.members, *snapshot.historical_members]
            if row.term or snapshot.term
        }), ensure_ascii=False)
    scope_body = body
    court = body
    rows = [(row, True) for row in snapshot.members] + [
        (row, False) for row in snapshot.historical_members
    ]
    for row, is_current in rows:
        body = scope_body
        term = snapshot.term
        if row.membership_id:
            term = row.term or snapshot.term
            if row.body_id and row.body_name:
                institution_key = f"official:{scope}:{row.body_id}"
                body = EntityEndpoint(
                    entity_id=key_entity_id(("institution_id", institution_key)),
                    type="PublicBody", label=row.body_name,
                    deterministic_key=("institution_id", institution_key),
                    properties={"jurisdiction": "DE-NW"},
                )
                entities.append(body)
        episode_key = (
            "current"
            if is_current
            else "historical:"
            + (
                row.service_end.isoformat()
                if row.service_end is not None
                else row.evidence_hash + row.locator
            )
        )
        if row.membership_id:
            episode_key = row.membership_id
        # The identity resolver may later replace this endpoint with an exact
        # verified external-identifier/DIP match. Names never mint identity.
        scoped = f"official:{scope}:{row.external_id}"
        person_id = (
            key_entity_id(("bundestag_id", row.bundestag_id))
            if row.bundestag_id
            else hash_entity_id("person", scoped)
        )
        person = EntityEndpoint(
            entity_id=person_id,
            type="Person",
            label=row.name,
            aliases=list(dict.fromkeys([row.name, *row.aliases])),
            deterministic_key=("bundestag_id", row.bundestag_id) if row.bundestag_id else None,
        )
        identifier = EntityEndpoint(
            entity_id=hash_entity_id("person-identifier", scoped),
            type="PersonIdentifier",
            label=scoped,
            deterministic_key=("external_id", scoped),
        )
        # Unknown parliamentary term never collapses offices across turnover.
        term_key = term or (snapshot_id if row.role == "member" else "service")
        office_key = json.dumps([scope, row.role, term_key, row.land], ensure_ascii=False)
        if row.membership_id:
            office_key = json.dumps(
                [scope, row.body_id, row.role, term_key, row.land, row.group], ensure_ascii=False,
            )
        office = EntityEndpoint(
            entity_id=hash_entity_id("office", office_key),
            type="Office",
            label=f"{body.label}: {row.role}" + (f" ({term})" if term else ""),
            deterministic_key=("office_key", office_key),
            properties={
                "scope": scope,
                "term": term,
                "role": row.role,
                "represented_land": row.land,
            },
        )
        if row.membership_id:
            office.properties["institution_id"] = row.body_id
        if scope == "bt" and snapshot.term is not None and snapshot.term.isdigit():
            office = bundestag_office(int(snapshot.term))
        member_id = hash_entity_id("roster-member", snapshot_id, row.external_id, episode_key)
        membership = EntityEndpoint(
            entity_id=member_id,
            type="RosterMembership",
            label=row.name,
            deterministic_key=("membership_id", member_id),
            properties={
                "scope": scope,
                "is_current": is_current,
                "snapshot_id": snapshot_id,
                "person_id": person_id,
                "office_id": office.entity_id if row.membership_kind == "office" else None,
                "external_id": scoped,
                "profile_url": row.profile_url,
                "term": term,
                "role": row.role,
                "represented_land": row.land,
                "group_label": row.group,
                "party_label": row.party,
                "constituency": row.constituency,
                "mandate_kind": row.mandate_kind,
                "service_start": row.service_start,
                "service_end": row.service_end,
                "source_updated_text": row.source_updated_text,
                "service_precision": row.service_precision,
                "time_basis": (
                    "historical_roster_observation"
                    if row.membership_id and not is_current
                    and row.service_start is None and row.service_end is None
                    else "source_service_date"
                    if row.service_start or (row.membership_id and row.service_end)
                    else "observed_current"
                ),
                "observed_at": snapshot.observed_at,
                "source_id": adapter.source_id,
                "evidence_hash": row.evidence_hash,
                "evidence_url": row.evidence_url,
                "evidence_locator": row.locator,
                "identity_status": "source_identified",
                "identity_candidates": "[]",
                "profile_member_class": row.profile_member_class,
                "conflicts": json.dumps(claim_conflicts(row.conflicts, row.identity_basis)),
                "profile_evidence_hash": row.profile_evidence_hash,
                "leadership": json.dumps(row.leadership, ensure_ascii=False),
                "service_evidence": json.dumps(row.service_evidence, ensure_ascii=False),
            },
        )
        if row.membership_id:
            membership.properties.update({
                "membership_key": row.membership_id,
                "membership_kind": row.membership_kind,
                "body_id": row.body_id, "body_name": row.body_name,
                "identity_basis": row.identity_basis,
            })
            if row.identity_basis == "source_observation":
                membership.properties["identity_status"] = "candidate_review_required"
        entities.extend([person, identifier, membership])
        if row.membership_kind == "office":
            entities.append(office)
        relations = [
            (identifier, "IDENTIFIES", person),
            (snapshot_node, "HAS_ROSTER_MEMBER", membership),
            (membership, "ROSTER_PERSON", person),
            (membership, "ROSTER_OFFICE", office),
            (person, "HOLDS_OFFICE" if is_current or (
                row.membership_id and row.service_start is not None
                and row.service_end is not None
            ) else "PARTICIPATED_IN_TERM", office),
            (office, "OFFICE_AT", body),
        ]
        if row.membership_kind == "group":
            relations = [relation for relation in relations if relation[1] not in {
                "ROSTER_OFFICE", "HOLDS_OFFICE", "PARTICIPATED_IN_TERM", "OFFICE_AT",
            }]
        for leadership in row.leadership if row.membership_kind == "office" else []:
            leadership_body = court if leadership in ("Präsident", "Vizepräsident") else body
            leadership_key = json.dumps([leadership_body.entity_id, leadership], ensure_ascii=False)
            leadership_office = EntityEndpoint(
                entity_id=key_entity_id(("office_key", leadership_key)),
                type="Office",
                label=leadership,
                deterministic_key=("office_key", leadership_key),
                properties={"scope": scope, "role": leadership},
            )
            entities.append(leadership_office)
            relations.extend(
                [
                    (person, "HOLDS_OFFICE", leadership_office),
                    (leadership_office, "OFFICE_AT", leadership_body),
                ]
            )
        if row.group and row.group.casefold() not in ("fraktionslos", "parteilos", "unabhängig"):
            group_body = body
            if row.membership_id and row.group_body_id and row.group_body_name:
                group_body_key = f"official:{scope}:{row.group_body_id}"
                group_body = EntityEndpoint(
                    entity_id=key_entity_id(("institution_id", group_body_key)),
                    type="PublicBody", label=row.group_body_name,
                    deterministic_key=("institution_id", group_body_key),
                    properties={"jurisdiction": "DE-NW"},
                )
                entities.append(group_body)
            group_key = json.dumps([scope, term_key, row.group], ensure_ascii=False)
            if row.membership_id:
                group_key = json.dumps(
                    [scope, row.group_body_id or row.body_id, term_key, row.group],
                    ensure_ascii=False,
                )
            group = EntityEndpoint(
                entity_id=key_entity_id(("group_id", group_key)),
                type="ParliamentaryGroup",
                label=row.group,
                deterministic_key=("group_id", group_key),
                properties={"scope": scope, "term": term},
            )
            entities.append(group)
            relations.extend(
                [
                    (person, "MEMBER_OF_GROUP" if is_current or (
                        row.membership_kind == "group" and row.service_start is not None
                        and row.service_end is not None
                    ) else "GROUP_EVIDENCE", group),
                    (group, "GROUP_AT", group_body),
                ]
            )
        for subject, relation, obj in relations:
            assertion = make_assertion(
                adapter, raw, subject, relation, obj, valid_from=snapshot.observed_at
            )
            assertion.assertion_id = hash_entity_id(
                "roster-assertion",
                snapshot_id,
                row.external_id,
                episode_key,
                relation,
                subject.entity_id,
                obj.entity_id,
            )
            assertion.provenance.evidence_channel = "structured"
            assertion.provenance.validity_basis = "roster_observation"
            # Source-dated BE-60 office episodes carry service time independently
            # of the later acquisition. Unknown dates remain observations.
            if row.membership_id and row.service_start is not None and relation in (
                "HOLDS_OFFICE", "OFFICE_AT",
            ):
                assertion.validity.valid_from = row.service_start
                assertion.validity.valid_to = row.service_end
                assertion.provenance.validity_basis = "source_service_date"
            if (row.membership_kind == "group" and row.service_start is not None
                    and relation == "MEMBER_OF_GROUP"):
                assertion.validity.valid_from = row.service_start
                assertion.validity.valid_to = row.service_end
                assertion.provenance.validity_basis = "source_service_date"
            assertion.provenance.roster_snapshot_id = snapshot_id
            assertion.provenance.evidence_document_id = row.evidence_hash
            assertion.provenance.evidence_member = row.locator
            assertion.provenance.source_url = row.evidence_url
            assertions.append(assertion)
    return NormalizedRecord(
        content_hash=payload_hash(raw.payload),
        kind="structured",
        assertions=assertions,
        entities=entities,
        errors=sum(bool(claim_conflicts(m.conflicts, m.identity_basis))
                   for m in [*snapshot.members, *snapshot.historical_members]),
    )


# Frozen legacy Bundestag Office identity inputs (moved from the retired DIP
# adapter, BE-59). They are hash inputs, never personal service dates; new
# periods use the scoped office key without inventing an unknown start date.
WAHLPERIODE_STARTS: dict[int, str] = {
    19: "2017-10-24",
    20: "2021-10-26",
    21: "2025-03-25",
}
_BT_BODY_ID = "BT"
_BT_TITLE_PREFIX = "Mitglied des Deutschen Bundestages"


def bundestag_office(period: int) -> EntityEndpoint:
    """Bundestag term office with the identity earlier graphs already hold."""
    title = f"{_BT_TITLE_PREFIX} (Wahlperiode {period})"
    office_key = json.dumps(["bt", "member", str(period), None], ensure_ascii=False)
    raw = WAHLPERIODE_STARTS.get(period)
    identity = (
        hash_entity_id(
            "office", _BT_BODY_ID, title,
            datetime.fromisoformat(raw).replace(tzinfo=UTC).isoformat(),
        )
        if raw is not None
        else key_entity_id(("office_key", office_key))
    )
    return EntityEndpoint(
        entity_id=identity,
        type="Office",
        label=title,
        deterministic_key=("office_key", office_key),
        aliases=[title],
        properties={"scope": "bt", "term": str(period), "role": "member"},
    )
