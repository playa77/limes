# BE-60 — NRW officeholders design

Date: 2026-11-28. Status: implementation design approved by the user on
2026-11-28; not implementation acceptance. Parent: [NRW expansion](../../NRW_EXPANSION.md), D-110/D-111.
Branch: `codex/be-60-nrw-officeholders`; live base `6db52a9c3d64`.

## Intent and approved scope

Make NRW public decision-makers and their institutional roles investigable in
the existing graph, evidence and public-office views. Deliver one complete BE-60
parent, including acquisition, persistence, queries, consumer compatibility and
qualification. No child is an independently complete delivery.

The user approved official OParl endpoints and public official fallback pages for
all covered cities, the 31 Kreise, RVR, LVR/LWL and the Landesregierung, plus
IT.NRW election results, and explicitly included all five Regierungsbezirke
(2026-11-28). This is source-category authorization, not evidence that any endpoint
works. [D-112](../../../DECISIONS.md#2026-11-28--d-112-r2--authorize-be-60-official-sources-and-regierungsbezirke)
records it. No additional source approval is needed inside these categories.

Required institutions and roles:

| Scope | Required coverage |
|---|---|
| Landesregierung | Ministerpräsident, ministers, Staatssekretäre and ministries |
| Each NRW Großstadt | Oberbürgermeister, honorary Bürgermeister, Verwaltungsvorstand, Rat, Fraktionen, committees, Bezirksvertretungen and Bezirksbürgermeister |
| All 31 Kreise | Landrat and Kreistag; explicitly map the equivalent Städteregion Aachen offices without dropping it from the 31 |
| RVR | Regionaldirektor and Verbandsversammlung |
| LVR and LWL | Direktor/in, Landesräte and Landschaftsversammlung |
| Five Regierungsbezirke | Regierungspräsident/in and the respective Bezirksregierung |

Municipal coverage includes both the 2020 and September 2025 council terms with
dated memberships. Preserve actual source service dates and unknown dates. An
election result does not prove that an elected person took office or still serves.
For other institutions acquire current official rosters, retaining dated history
encountered in those sources; do not silently add exhaustive historical backfill.

`limes.geo_scope` owns the canonical administrative identifiers and the Großstadt
set. Derive and pin the latter from a dated IT.NRW population table using the
approved threshold of at least 100,000. Record the reference date, original URL,
hash, licence and transformation. Resolve administrative boundary exceptions
explicitly. Do not freeze an unverified city count from a web search summary.

## Approaches

1. **Extend existing public offices (recommended).** Reuse its archive,
   acquisition progress, identity resolution, structured loading, authenticated
   API and generic client. Add shared OParl parsing and explicit official-page
   mappings, preserving separate jurisdiction/body/term coverage. Requires
   additive support for multiple offices and historical memberships.
2. **A separate municipal pipeline.** Easier to isolate initially, but duplicates
   archiving, identity, recovery and public-office semantics. Reject because it
   would create competing coverage and identity systems.
3. **OParl alone.** Shares one format but cannot meet the approved official-page
   fallback scope. Reject because missing endpoints would silently shrink BE-60.

The recommendation is a builder proposal, not a claim that the user selected
its technical details. Existing Python, Neo4j and React architecture remains.
No new service, dependency, paid extraction or data acquisition job is required
to implement or test it.

## Acquisition and qualification

Before adapter coding, build a source matrix for every required institution and
channel. Each row records its stable jurisdiction key, official discovery page,
exact selected endpoint, official evidence of any hosted-provider association,
format/version, allowed hosts and paths, access/usage rules, role mapping,
2020/2025 availability, pagination, independent reconciliation evidence and
dated raw fixture hashes. Official HTML is a supported acquisition format, not
an operator-supplied dataset prerequisite. An unavailable source or term remains
a precise full-package blocker; do not register a guessed or empty adapter.

Select NRW by named jurisdiction and body at the source. OParl traversal starts
from the qualified Body, follows only its roster-relevant persons, organisations,
memberships and legislative terms, and validates cross-references. Do not fetch
meeting agendas, papers, private contact directories or a nationwide corpus.
Support OParl 1.0/1.1 only as demonstrated by qualified fixtures. Embedded objects,
linked objects and paginated lists must resolve to the same scoped identities.
The published [OParl specification](https://dev.oparl.org/spezifikation) is the
format authority; its availability does not qualify an individual installation.

Official HTML parsers use source-specific selectors and role mappings, shared
only where fixtures demonstrate the same format. Missing required rows, changed
layout, malformed dates, conflicting duplicate IDs, unresolved required links
and pagination cycles fail visibly. Unknown optional fields remain unknown.

Archive exact bytes before parsing. Durable cursors are progress, never coverage;
reuse cached bytes only under the qualified plan/version and preserve their
original retrieval timestamps. Retry resumes only on explicit job resubmission.
A fresh recheck must establish a coherent roster before a successful snapshot.
Deleted rows do not fabricate resignation dates or remove archived evidence.

Use the existing finite transport/run controls. Per new source, begin with one
in-flight request and at least one second between request starts. Aggregate by
the actual provider quota; independent providers may progress concurrently.
Respect a stricter published limit and Retry-After. A logical request has at most
three transport attempts, including shared-client retries, with exponential
backoff and jitter; no retries for denied access. Source qualification budgets
and runtime page/byte/elapsed bounds must be recorded before repeated requests,
using the matrix's observed pagination rather than an invented completeness cap.
Bound exhaustion is partial/failure, never successful truncation.

## Identity, offices and time

Preserve `nw`, `bt`, `br`, existing source IDs and canonical entity identities.
Namespace new scope keys by administrative identifier and institutional channel;
publish the exact keys in the qualified source matrix. Registration remains
owned by `build_default_registry`, with infrastructure built by composition.

Separate person identity, institution, sub-body, term, office, mandate episode
and acquisition observation. A person may hold several roles in the same body
and several bodies in one term. Provider person IDs resolve people; provider
membership IDs identify episodes. Identical role names in two committees must
not collapse offices. A repeat appointment after a gap retains both episodes.

Extend the roster wire model additively with body identity/name, term identity,
office role and membership/episode key. Keep old fields/defaults readable.
Normalize institutions and committees as `PublicBody`; Fraktionen remain
`ParliamentaryGroup`, with `GROUP_AT` pointing to the correct council/body.
Use existing `Person → HOLDS_OFFICE → Office → OFFICE_AT → PublicBody` semantics.
Do not infer party membership from a Fraktion or a name. Cross-provider identity
joins require verified identifiers or reviewed evidence; name matches remain
explicit unresolved candidates. No automatic global identity merge.

Add only the ontology properties needed for institution and episode linkage and
source-dated history. Version ontology, wire models, validation, persistence and
consumer mirrors together, with an idempotent additive migration and rollback
compatibility evidence. BE-61 board/delegation relations remain outside BE-60.
Record material schema choices in a separate ADR before their implementation.

Known individual service dates control dated office assertions; term boundaries
alone do not supply individual entry dates. Current observation time remains
distinct from service time and assertion `recorded_at`. A historical roster
captured today supplies historical service evidence, not a claim that its members
serve today. Preserve contradictions and source date precision. Preserve old
BE-56 observations and historical query behavior; do not restamp them.

## Coverage, queries and client

Reconcile memberships by body, role/channel and term, separately from distinct
people. A jurisdiction-wide matching total cannot hide a missing committee or
historical term. Require acquired IDs, persisted episode IDs, unresolved
identities, failed rows, freshness, known expected set/count and its provenance.
Nominal legal seat totals and IT.NRW vote totals do not prove a serving roster.
Unavailable independent counts remain visibly unverified. Expose missing,
failed, partial, unverified and reconciled states without upgrading weaker proof.

Extend the authenticated `/public-offices` query additively for body/term and
dated membership selection. Historical term queries must return the acquired
historical episodes instead of filtering them out as non-current. Keep valid-time,
observation-time and belief-time meanings explicit; preserve existing parameters
for the three existing scopes. Responses stay bounded, with explicit truncation.
Do not execute one unbounded database scan per newly added sub-body.

Update the existing public-offices view and API mirrors to show institution,
role, term, dates, evidence and per-body coverage. Scope/body choices come from
the API; no embedded city list or ontology literals in the desktop. Reads perform
no acquisition. Retain current empty, failure, retry and late-response handling.

## Implementation boundaries and prerequisites

Expected touchpoints: `src/limes/geo_scope.py`, reference data,
`src/limes/public_offices/` catalogue/models/acquisition/parsers/normalization/
service, `src/limes/sources/public_offices.py`, registry and composition,
ontology plus additive migration, the authenticated public-offices router,
desktop API mirrors and existing view, fixtures and affected tests.
Split new format parsers into focused modules; avoid a broad pipeline refactor.
Update core contracts, source scope, roadmaps, changelogs and verification with
the delivered behavior; regenerate runtime docs through their generator.

Actual prerequisites: qualified official sources for all required scopes and
terms, a frozen canonical `venv/`, working disposable Docker/Neo4j and the
existing web toolchain for consumer checks. The current checkout has no `venv/`;
`uv`, Docker and pnpm executables exist, but dependency setup and Docker service
access have not been verified. No unrelated ingestion, deployment, paid model
quality or operator dataset is a prerequisite for offline implementation.

No staging, commit, push, PR publication, merge, deployment or production data
run is authorized by this design. Branch creation and local development are
within the implementation request. Preserve unrelated files and secrets.

## Acceptance checklist — complete BE-60

- [ ] A1: Dated IT.NRW-derived geography and complete source/role/term matrix;
      every required jurisdiction and channel qualified with public fixtures.
- [ ] A2: Bounded OParl and official-page acquisition, archived provenance,
      allowed-link traversal, coherent snapshot recheck and durable resubmission;
      failures cannot advance successful coverage.
- [ ] A3: Multiple offices, bodies and episodes retain stable identities;
      same-name people stay distinct; no fabricated service/party dates;
      2020/2025 history and all existing `nw`/`bt`/`br` identities remain readable.
- [ ] A4: Actual normalization/load/replay on disposable Neo4j proves additive
      migration, bitemporal history, contradictions and source-isolated recovery.
- [ ] A5: Authenticated API and existing client expose all approved scopes,
      historical terms, body/role coverage, evidence, missing/partial/stale states
      and bounded responses; reads never acquire data.
- [ ] A6: Affected checks and shared invariants pass, then one unchanged full
      candidate passes canonical qualification, including web and runtime-stack
      lanes; docs, generated runtime and acceptance records agree.

Meaningful regressions include one person in two roles/bodies, term turnover
with a re-entry gap, missing historical term, mixed-time pagination, non-allowlisted
links/redirects, private contact fields, missing required membership link, source
date precision, partial loads and legacy snapshot replay. Share invariant tests
across formats instead of copying a suite for every city.

Implementation acceptance is separate from deployed population. No full NRW
loaded-roster, freshness or successful production acquisition claim follows from
fixtures or automated qualification. Any failed prerequisite or acceptance item
remains open on this same parent branch.
