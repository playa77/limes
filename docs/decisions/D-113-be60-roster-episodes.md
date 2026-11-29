# D-113 — BE-60 body and membership episode identities

Date: 2026-11-28. Status: accepted for implementation within the user-approved
[BE-60 design](../superpowers/specs/2026-11-28-be-60-nrw-officeholders-design.md).

## Context

BE-56 assumes a scope-level body and one current role per external person ID.
BE-60 requires the same person on several committees and in distinct dated
episodes. Actual public ALLRIS Kreis rows retain individual start/end dates;
OParl supplies separate Person, Organization and Membership identities.
An election candidate name is not evidence of an officeholder or service dates.

## Decision

Add optional `membership_id`, `body_id` and `body_name` to roster members.
Legacy rows retain their existing IDs and interpretation. For new rows the
membership ID, scoped by source/scope and observation, identifies the episode;
the external person ID still identifies the person. Office identity includes
scope, body, role, per-row term and represented Land. Bodies use scoped official
institution keys. Persist `membership_key`, `body_id` and `body_name` on new
membership artifacts for set reconciliation and filters.
A JSON `term_index` on the snapshot retains acquired term identities independently
of loaded membership nodes. Exact JSON string tokens permit bounded snapshot
selection without depending on successful loads or introducing a graph plugin.
Body/role/term choices and coverage derive from the complete acquired index;
metadata has an explicit global response bound and truncation flag. Whole-source
counts do not certify sub-body independent counts. Group membership labels remain
observation evidence; council service dates do not date Fraktion entry.
Explicit OParl Fraktion episodes use `membership_kind=group` (legacy default:
`office`), retain their independently sourced group dates, and emit no council
Office or office-holding assertion. The discriminator is retained in acquired
indexes, membership artifacts, API choices and body/role/term coverage, so a group
role cannot collapse into a council mandate with the same label.

Offices expose the new optional `institution_id`; the legacy `body_id`
identifying key stays protected by the loader and is not repurposed.

Use per-row term before snapshot term. Explicit dated historical office episodes
emit `HOLDS_OFFICE` with their actual half-open service interval; recording time
remains the observation/retrieval time. End-date conversion from inclusive source
dates belongs to the qualified parser. Unknown historical dates retain
`PARTICIPATED_IN_TERM` observation evidence; do not assert current service.
Unchanged legacy observations retain BE-56 relation/time semantics.

Add the optional artifact properties in ontology 1.5.0. Migration is additive:
no existing node, identity, property or assertion is rewritten. Old archives
remain readable; restoring a pre-migration backup remains the way to run an older
binary against a graph subsequently populated with new schema data. No deployed
migration is executed by this work.

## Alternatives and consequences

Using person IDs as membership IDs loses multiple roles. Splitting one person
into one identity per office breaks investigation joins. Replacing all legacy IDs
would require an unrelated data repair. The additive design avoids those effects,
but coverage consumers must reconcile membership keys separately from person
identifiers and historical queries must include ended episodes explicitly.

Acceptance evidence: `tests/unit/test_be60_episodes.py`, followed by the approved
full-parent graph/API/replay acceptance. Unit evidence alone is not BE-60 closure.
