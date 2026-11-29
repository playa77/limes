# D-114 — Retain roster rows without persistent person identifiers

Date: 2026-11-28. Status: accepted within approved BE-60 implementation.

## Context

Official LWL disclosure cards and some ended Warendorf memberships have names
but no person link. Some government profile URLs identify an office whose holder
can change. Treating an office URL or a name as a stable person identifier could
merge successors or namesakes. Dropping these rows would hide required evidence.

## Decision

Retain such rows under an explicitly observation-scoped external identity derived
from original content hash and DOM locator, with `identity_basis` equal to
`source_observation` and identity review required. Missing-identifier uncertainty
is an identity warning, separate from contradictory source claims. Do not merge observations by name. A verified external
identifier or existing operator identity review may establish a canonical link.
Changing raw bytes never silently proves that the same named person continues.

An individually named official profile/provider person ID remains a source
identifier; an office-only page is not one. Body/role/episode identity stays
separate from person identity (D-113). Fraktionen attach to the explicitly sourced
parent council/body, not automatically to every committee on which members sit.

## Alternatives and consequences

Rejecting the whole roster hides usable named evidence. Name-only or office-URL
matching creates false canonical identities. Observation identities retain the
facts and the uncertainty but may create multiple unresolved candidates over time;
coverage remains partial until reviewed. Existing BE-56 rows preserve their
default identifier basis. No deployed identity repair or blanket acceptance is
authorized by this decision.

Acceptance: unit episode/parser regressions and the full BE-60 graph/API identity
review checks; [approved design](../superpowers/specs/2026-11-28-be-60-nrw-officeholders-design.md).


## 2026-11-29 implementation clarification

Replaying an observation identifier does not promote it to verified identity.
Only the explicit audited canonical identity review can resolve that uncertainty;
reads honor the review's belief time. Known legacy missing-identifier warning
strings in old archives are interpreted through `identity_basis`, without
suppressing genuine source contradictions. Raw archives remain unchanged.
Identity uncertainty keeps coverage partial but is not a failed parse; a source
contradiction still fails the run even when identity has been reviewed.
