# LIMES delivery roadmap

## BE-60–BE-62 — NRW entity expansion (planned, 2026-11-17; BE-60 implemented, 2026-11-29)

[Plan](NRW_EXPANSION.md), decisions D-110/D-111. Three parent packages:
**BE-60** officeholders (municipal government of every NRW Großstadt plus the
Landesregierung, Kreise, RVR and LVR/LWL bodies — D-111); **BE-61** ownership and boards (city and state holdings,
corporate boards, board-related ontology changes); **BE-62** civil society
(media incl. WDR, churches and Kammern, foundations and Vereine, party
Landes- and Kreisverbände, sport, culture,
`wikidata_nrw` subclass fix). Source approvals and size thresholds are decided
per package before coding; no expansion source is registered. BE-60's official
source categories and all five Regierungsbezirke were approved on 2026-11-28
(D-112); its [implementation design](superpowers/specs/2026-11-28-be-60-nrw-officeholders-design.md)
is approved. BE-60 implementation is merged into main in PR #34 (`447cbb8`, branch
`codex/be-60-nrw-officeholders`), covering multi-format acquisition, 75 catalogued scopes,
episode identities, ontology 1.5.0, API coverage and web client updates; candidate qualification
(A6) and production data runs remain open ([progress and remaining work](BE60_IMPLEMENTATION.md)).
BE-61/BE-62 remain unstarted.

## BE-59 — Nordrhein-Westfalen rescope (2026-11-17)

[Full package contract](NRW_SCOPE.md), branch `claude/gracious-sagan-hfh9fq`, live
base `846ef04e6a13`, decisions D-107/D-108. The product narrows from Germany and
the EU to Nordrhein-Westfalen; time window, entity and relation types unchanged.
Every retained source selects NRW at the source. EUR-Lex, GDELT, OffeneRegister,
Gesetze im Internet, Bundestag DIP and 18 non-NRW roster scopes are retired;
`wikidata_nrw` and `recht_nrw` (NRW state law through an interface built on the
portal's public pages) are added. Implementation acceptance N1–N7 and its limits are in
[VERIFICATION](VERIFICATION.md): graph-backed integration/acceptance lanes were
not executable without Docker locally and passed in PR CI (OI-38 closed). OI-37 is closed by `recht_nrw`. No production ingestion, purge or deployed
graph reconciliation is part of this package.

## BE-58 — Source acquisition from 2020 (2026-11-12)

[Full package contract](SOURCE_DATA_SCOPE.md), branch
`codex/be-58-data-scope-2020`, live base `7ccdd365fc80`. All sources remain
mandatory. The inclusive acquisition floor does not exclude older facts inside
current snapshots or constrain query/as-of dates. Scoped acquisition identities,
completeness, replay, source/API/desktop wording and qualification belong to this
single package. A1–A6 pass in the frozen full candidate ([evidence](VERIFICATION.md));
this is local implementation acceptance. Production reconciliation and existing ingestion blockers remain
separate from implementation qualification.

This is the coordination index. There are exactly two authoritative package
sequences: [backend BE-](BACKEND_ROADMAP.md) and [desktop DC-](DESKTOP_ROADMAP.md).
The [documentation index](INDEX.md) identifies each document's authority; the
[baseline audit](BASELINE_AUDIT.md) records history and evidence limitations.
Historical bare WP numbers must be qualified as backend or desktop. Old counts,
unticked archived plans and merged commits are never substituted for acceptance.

## Ingestion reliability — BE-57 (merged in PR #30, 2026-11-10)

Branch `codex/be-57-corpus-ingestion-reliability`, live base `5f6456b2b40c`, merged in PR #30 (`7ccdd36`).
[Acceptance and every-source audit](CORPUS_INGESTION_RELIABILITY.md) cover TED bulk
packages, durable acquisition/load recovery, initial corpus scope, paging,
partial-source failures and honest progress. This supersedes the older candidate
labels below for current delivery. Full corpus ingestion remains a product blocker;
automated qualification cannot certify deployed coverage. Current FSD availability,
live OSM capacity, historical update discovery and full inventory/freshness
reconciliation retain explicit evidence obligations. The stopped data run is not
restarted as part of implementation verification.

## German parliamentary members and federal officeholders — BE-56 (merged in PR #26, 2026-11-07)

The implementation candidate covers every serving member of the Bundestag and all 16 state
parliaments, including Berlin, Bremen and Hamburg, plus all serving judges in both
Bundesverfassungsgericht Senates, regular/deputy Bundesrat members and the serving
Bundespräsident or Bundespräsidentin. A complete current DAX board
roster is not a prerequisite. [Implementation plan and full acceptance checklist](GERMAN_PARLIAMENT_MEMBERS.md)
define all 21 coverage scopes, canonical people, institution-appropriate offices,
party/group distinctions, dated provenance, migration, bounded acquisition and
per-institution completeness evidence. Deliver as one full BE-56 package, with required
API/desktop compatibility in the same delivery. Implementation branch:
`codex/be-56-german-parliament-members`, from live-verified main `d967bae244dc`, merged in PR #26 (`af403c4`).
[Source qualification](BE56_SOURCES.md) and [verification](VERIFICATION.md) record evidence.
A1–A6/A8 have implementation evidence; A7 remains open because the runtime-stack
fixture exceeds this executor’s 8 GB disk. Five lanes / 1,397 tests pass; full
local acceptance requires a complete passing candidate on sufficient storage.

The candidate implements all state mappings; fixture qualification does not establish
production loaded membership. Current-as-of acquisition is the initial scope; exhaustive historic
backfill is excluded. Existing ingest/operator gaps retain their recorded owners.

## Adaptive OSM acquisition — BE-50 (merged in PR #19)

Branch `codex/be-50-adaptive-osm-acquisition`, live base `54c6a1a3efa2`, merged in PR #19 (`6f77a00`).
[Acceptance and limits](OSM_ADAPTIVE_ACQUISITION.md) cover durable subdivision,
finite request/depth limits, leaf completeness and graph recovery. Deployment and
live national capacity remain unverified; qualification is recorded separately.

## Third-ingest repair — BE-49 (merged in PR #18, 2026-10-31)

Branch `codex/be-49-third-ingest-repair`, verified live-main `d5abd10fc055`, merged in PR #18 (`54c6a1a`).
[Completion checklist and evidence](INGEST_THIRD_RUN_REPAIR.md) cover the Wikidata
read-action regression and bounded, archived, resumable OSM acquisition together.
The operator reports BE-48 deployed successfully and Transparency Register loaded;
that does not replace the previously blocked isolated runtime qualification.
TED/FSD availability, live OSM capacity, GDELT backlog and paid-quality evidence
remain separate. Implementation/source/graph checks pass (1,315 cases), but the
required runtime-stack lane remains blocked by reproduced executor disk exhaustion.
The user subsequently authorized staging, commit, push and PR creation on
2026-10-31. Publish as a draft with qualification blocked; merge, deployment and
production data runs remain separate.

## Second-ingest repair — BE-48 (merged in PR #17, 2026-10-31)

Branch `codex/be-48-ingest-rerun-repair`, live-main base `a0ec26f92c7e`, merged in PR #17 (`d5abd10`).
[Scope, acceptance mapping and limitations](INGEST_RERUN_REPAIR.md) cover the
complete second-run repair: extraction wire contract/diagnostics, continuing
curated feeds, verified RSS replacement, server cooldowns and strict XML repair.
GDELT/law counters are explained without introducing paid extraction or fabricated
edges. Implementation checks pass; full runtime qualification is blocked by confirmed
executor disk exhaustion (VERIFICATION). External limits remain explicit. The user authorized staging, commit, push and PR
creation on 2026-10-31; merge, production runs and deployment remain separate.

## Ingest repair — BE-47 (merged in PR #15, 2026-10-29)

Current branch `codex/be-47-ingest-repair`, live-main base `f1e773812baf`, merged in PR #15 (`8d4f64c`).
The user explicitly requested completing this parent before another full ingest.
[Acceptance and source qualification](INGEST_RUN_DIAGNOSIS.md) map the complete
error record to delivered behavior and bounded public-source evidence. Current
GLEIF/TED/OffeneRegister/Transparency migrations, bounded default catch-up,
initial-failure anchors, archive manifests and failure reporting are implemented.
Complete local acceptance passes: the final frozen candidate passed all five
suites (1,289 tests, no failures/errors/skips) and shared guards with no source
drift. VERIFICATION records the exact source and scoped evidence.
FSD's HTTP 500 and OSM's timed-out tiny query are external availability observations,
not a claim of deployment or successful operator acquisition. No production/paid
run, staging, commit, push or PR is requested by this implementation instruction.

## Desktop qualification — DC-14 (merged in PR #14, 2026-10-29)

Branch `codex/dc-14-desktop-qualification`, live-fetched base `a434adc0fe4b`, merged in PR #14 (`f1e7738`).
Complete parent: desktop correctness and explicit acceptance qualification.
Prerequisites: merged authenticated API/DC-01–13/DC-15/DC-16, canonical frozen
venv, disposable Docker. Reference Ubuntu X11/Wayland hardware, an administrator
production deployment, and the absent original review log are external evidence
obligations, not prerequisites for implementing the repairs.

Acceptance checklist, recorded before coding:

- [x] OI-10: preserve admissible relation/direction/target selections and propagate
  changed upstream types through every downstream hop; validate submitted specs.
- [x] OI-11/18: conforming local coordinate map with no external tiles; enforce a
  deny-by-default WebEngine resource policy and prove forbidden requests blocked.
- [x] Repair and exercise actual JS/Qt selection, map geometry and both temporal
  axes, redraw current results, preserve unknown evidence and coverage.
- [x] Qualify startup responsiveness, API degradation/recovery, navigation,
  confirmation and asynchronous backup observation; retain exact candidate evidence.
- [x] Explicit current desktop re-review and requirement/AC disposition; preserve
  OI-05 historical gap and name unmeasurable platform/deployment obligations.
- [x] Affected/shared checks, then one authoritative full candidate run; record
  source identity, results, change accounting and remaining external blockers.

Map decision: keep NFR-DC-072 unchanged. Use local Leaflet coordinates/relations
without any basemap or provider, visibly label that limitation. This is a conforming
map repair, not an exception permitting external tile traffic.
No staging, commit, push, deployment or production data run is requested.

## Runtime delivery — BE-46 (merged in PR #13, 2026-10-29)

Selected complete parent on `codex/be-46-entity-enrichment`, live-fetched main
`b89287512335` (BE-45 merged in PR #12), merged in PR #13 (`a434adc`). Baseline passed after clean fast-forward.
Prerequisites: independent DE/EN revision and German/European Yahoo fixtures,
field/access/retention review in tests/fixtures/enrichment/README.md, existing
mixed-channel and qualified-claim paths. Reviewed explicit company/QID/listing
mappings preserve registry entity IDs; bare names/tickers never merge companies.
Trust ranks: Wikipedia 0.65, Yahoo Finance 0.70 (secondary observations).
Additive ontology 1.2.0; immutable source/section snapshots and typed observation
properties, no snapshot disappearance retraction. Unknown source/term dates stay
null; retrieval is the observation interval start when source validity is unknown.

- [x] Both registered adapters, bounded operator selections/jobs, archived original
  responses, idempotent replay/checkpoints/backoff and partial-failure visibility.
- [x] Exact DE/EN revision context, attribution and shared qualified extraction.
- [x] Reviewed company/security/listing identity and unresolved holder/person candidates.
- [x] Available governance, named holdings, separate aggregate ratios and calendar/
  actual-report metadata with source dates, units and row/field locators.
- [x] Versioned ontology/property/loader/API migration, immutable history and
  source-section isolation; existing registry and news evidence preserved.
- [x] Authenticated source/section/freshness/evidence reads, ontology queries and
  desktop mirror/evidence compatibility; no consumer fetches.
- [x] Independent fixtures, failure/missing cases, disposable graph/API and full
  candidate evidence, with measured boundaries retained.

Local implementation acceptance passes for the full BE-46 parent. Both adapters,
ontology 1.2.0/property persistence, reviewed identity, source-section history,
authenticated API and desktop compatibility satisfy the checklist. All five final
candidate suites pass (1,256 tests; zero failures/errors/skips), with source-bound
evidence in VERIFICATION and work/be46/final-5/. The same candidate passes lint,
strict types, docs/generation, runtime guards, whitespace and live baseline checks.

Both sources remain secondary and incomplete; missing terms, currency, shareholder/
board/report coverage and identity stay explicit. Bounded source-format checks do
not imply production acquisition, paid quality or deployment. No staging, commit,
push or publication occurred. BE-45/DC-14 retain separate release/platform limits.

Publication update: after local acceptance, the user explicitly requested preparing
and opening a PR for this session, authorizing staging, commit and push.
The qualified source fingerprint remains unchanged; merge and deployment
remain separate.

Local implementation and candidate qualification pass; the final report is
`work/dc14/final-2/report.json` (1,265 cumulative passes, no failures/errors/skips,
no source drift). VERIFICATION retains exact source identity, lane durations,
the failed first candidate and repeated-NL history repair. OI-10/11/18 close.
REF-DC-1, DEP-DC-1 and HIST-DC-1 remain explicit external evidence obligations in
DESKTOP_QUALIFICATION; local acceptance is not blanket Ubuntu/deployment/historical
review certification. The user subsequently authorized staging, commit and push to open the DC-14 PR.
Merge and deployment remain separate.

## Previous qualification delivery — BE-45 (2026-10-29)

Branch `codex/be-45-qualification`, live-fetched baseline `44ab4eb605a2`.
The user selected BE-45 and explicitly waived operator-evidence and separate
production/paid-run authorization requirements. No production endpoint, credentials
or model run is required for this delivery. Waived evidence remains unmeasured;
this is candidate qualification, not a claim of production or paid-model quality.
Existing DC-14 platform/map obligations remain on that track.

Acceptance checklist, defined before implementation:

- [x] Reproducible fail-closed candidate runner records source fingerprint, exact
  commands, durations, logs and JUnit results; missing/failed/interrupted checks or
  source drift cannot produce a passing qualification.
- [x] Run all five disposable/offline suites and shared lint/type/docs guards once
  on the final candidate; keep bounded main smoke and independent hosted CI lanes.
- [x] Exercise physical dump restoration with known graph content, beyond merely
  producing a nonempty backup; record bounded fixture resource/storage observations.
- [x] Record hosted CI evidence where available and disposition all BE-45 issues,
  distinguishing direct verification, explicit waiver and surviving DC obligations.
- [x] Preserve reproducible artifacts and exact acceptance limits, review workflow
  latency evidence and update roadmap, verification, decisions and changelog.

Prerequisites: working canonical venv, managed disposable Docker, merged BE-44
contracts and the user's waiver. Production services and paid model calls are not
needed to exercise the candidate. Unknown original review findings cannot be
reconstructed; any waiver must not be described as recovered evidence.

All five acceptance items pass under D-84. The final report and source manifest
are retained in `work/be45/final/`; VERIFICATION records exact commands, suite
results, recovery/resource observations and limits. No runtime/test/tool source
changed after the freeze. The user subsequently requested PR publication,
authorizing staging, commit and push. No merge or deployment is requested.
BE-46 is the next backend implementation package; external production/model and
DC-14 obligations remain explicit rather than being relabeled as verified.

## Previous runtime delivery — BE-44 + DC-16 (2026-10-29)

Branch `codex/be-44-temporal-investigation`; live-main baseline `84c832df3cd5`
(PR #10). Prerequisites satisfied: BE-43/DC-15 merged, typed claims and
archive/version lineage exist; cross-source overlap is exercised on a disposable
fixture graph. Provider selection/evaluation acquisition belongs to implementation
(D-82), never an operator-supplied procurement/corpus gate. The user subsequently
requested PR publication after local acceptance; no production data run is requested.

Acceptance checklist (one complete paired parent):

- [x] Bounded investigation queries combine claims, coded observations and
  source-stamped assertions with validity and recorded-time filters and coverage/gaps.
- [x] Event candidates remain unresolved hypotheses; explicit operator reviews
  preserve alternatives, rationale and append-only recorded-time history without
  merging identities or rewriting source claims. Dependent reporting stays visible.
- [x] Proposal → denial → agreement → later official/registry evidence survives
  graph/API round trip, contradiction/history filtering and replay.
- [x] Paired desktop network/timeline/evidence navigation and temporal filters
  distinguish claims from factual edges, unknown precision and source dependence;
  API failures and late replies cannot show stale evidence as current results.
- [x] Affected/shared checks plus one authoritative full candidate run; record
  exact evidence, validation measurements and remaining external qualifications.

Local implementation acceptance passes for the complete BE-44/DC-16 parent.
`news/developments.py` and news routes deliver bounded cross-source temporal reads,
coverage and explicit event-match reviews. `views/developments.py`, API mirrors
and the investigation tabs deliver network/map/timeline and evidence navigation.
The disposable scenario proves proposal/denial/agreement/official-award and coded
evidence coexistence, historical filters, review replay/history and unchanged
factual edges. Container acceptance proves the API archive mount is read-only.
All five final suites plus lint/type/docs/whitespace checks pass at the exact
source fingerprint in VERIFICATION. The user subsequently requested preparing
and opening a PR, authorizing staging, commit and push. Production operations
remain outside this delivery. BE-45 retains live,
manual/platform, paid quality, resource/recovery and hosted-status qualification.

## Previous runtime delivery — BE-43 + DC-15 (2026-10-28)

Branch `codex/be-43-dynamic-news`, live-fetched main `b1afc86ab283`.
The user confirmed: tracked means an entity or relation belongs to an ongoing
investigation that LIMES actively keeps informed about. LIMES discovers, sets up
and acquires relevant feeds dynamically, adapting to tracked entities/relations.
Provider setup and evolving evaluation material are implementation responsibilities;
a supplied agency subscription or pre-existing corpus is not a coding prerequisite.
BE-42 is merged. No publication, production ingestion or paid run is requested.

Acceptance checklist (one integrated parent including DC-15):

- [x] Persistent investigation entity/relation tracking, pause/resume, dynamic
  identity/alias-based DE/EN feed discovery and automatic bounded worker acquisition.
- [x] Archive-linked dispatch/version/correction/syndication lineage, honest
  publication/text availability and per-investigation checkpoints; visible partial
  failures, manual failed-job replay, bounded jobs and rate/backoff behavior.
- [x] Typed attribution, modality, assessment, event lifecycle and time precision;
  qualified source→extraction→resolution→graph→API round trips with contradictions
  preserved, no unqualified denial/proposal edges or implicit event merging.
- [x] Versioned schema/prompt/cache contracts and additive migration with old
  qualifiers unknown; filtering and explicit work limits across consumers.
- [x] Desktop investigation controls and qualified evidence display, uncertainty,
  source/evidence inspection and paired analyst-facing regression acceptance.
- [x] Independently annotated DE/EN behavioral fixtures, evolving evaluation capture,
  disposable graph/API evidence and one full pre-merge candidate check.

Local implementation acceptance passes for the complete BE-43/DC-15 parent.
TrackingStore/NewsAdapter/worker cover the tracking and acquisition obligations;
the shared schema/resolver/loader and disposable graph/API scenario cover qualified
claims, preserved versions and replacement ownership. NewsView, shell relation
selection, API mirrors and timeline tests cover DC-15. VERIFICATION records the
exact candidate, final suites, source-format inspection and evidence boundaries.
The user subsequently requested preparing and opening a PR, authorizing commit
and push of this candidate. No deployment, production ingestion or paid evaluation
was requested or performed. Public RSS supplies headlines and
snippets: full article text and original-agency correction metadata remain explicit
unknowns where the source does not supply them. This is not paid-model quality,
licensed full-text coverage or production qualification.

## Historical runtime delivery — BE-42 (2026-10-28)

Branch `codex/be-42-ingestion-repair`, live main `b093599d3667`; clean
fast-forward reconciled before implementation. BE-41 and BE-46 planning are
merged. Prerequisites: upstream export pinned by NEWS_REVIEW (SHA-256 verified),
official 61-column codebook, GeoNames FIPS/ISO crosswalk, and the channel decision
below. No agency access, production data or paid calls are needed.

Acceptance checklist:

- [x] Official ZIP/61-column TSV transport, filename and bounded parsing.
- [x] FIPS conversion, all documented geography types and fractional slot ceiling.
- [x] Export hash/member/row/event/report/DATEADDED evidence persists to graph/API;
  SQLDATE remains event time, missing article text is visible.
- [x] Structured and document output load independently across gate/cache/empty
  extraction, partial failure and retry; checkpoint/reextract ownership prevents loss.
- [x] Independent upstream fixture and disposable pipeline/graph scenario plus
  affected/shared checks and full candidate verification; direct OI-19..22 evidence.

Channel decision: a normalized record may contain both structured payload and a
real document. Process structured content first, then document independently;
GDELT exports supply coded observations only, never synthetic article text.
Keep report links and a missing-text marker. Mentions ingestion is not required
for this repair: only the export's SOURCEURL association is claimed; full mention
coverage and article acquisition remain explicit gaps for BE-43. Cache entries
belong only to document extraction. Coded evidence gets its own row-scoped identity;
reextract touches extracted assertions only after successful replacement load.
No checkpoint advances after record errors or beyond the fetched window.

BE-42 implementation and local acceptance pass; the user requested PR publication after verification;
merge remains pending. Direct closure evidence and full candidate results are recorded in
VERIFICATION and OPEN_ISSUES. No production ingestion, paid calls, deployment or
hosted required-status qualification is claimed. BE-43 is next in the numbered
backend sequence, now active under the confirmed dynamic tracking contract;
BE-46 can follow BE-42 independently at its documented prerequisites.

## Current documentation delivery — BE-46 planning (2026-10-28)

Selected scope: document Wikipedia entity context and Yahoo Finance company,
governance, shareholder structure and earnings/report metadata. PR branch `codex/entity-enrichment-design`;
base `b9d940a`, verified by the live-fetch baseline checker before publication.
The user subsequently requested a PR for this documentation delivery; runtime
implementation remains unstarted. Prerequisites are the user's approved scope/provider,
current source inspection and existing architecture/package contracts.

Documentation acceptance:

- [x] Preserve German and European policy scope; defer comprehensive EU-27 coverage.
- [x] Integrate both adapters and shareholder semantics into core design and
  technical specification, including identity, provenance, persistence and API.
- [x] Define BE-46 dependencies, prerequisites and full implementation acceptance;
  mark both adapters planned, with source availability and completeness limits.
- [x] Keep generated runtime architecture, overview and document navigation aligned;
  record D-80 and validate documentation links, generation and existing guards.

This is the requested planning/documentation step, not BE-46 implementation
acceptance. The full BE-46 implementation checklist remains unchecked in the backend
register. BE-41 was merged in PR #7; BE-42 was the next runtime repair at this
planning handoff and is now verified in the active delivery above.

## Historical delivery: BE-41 — repository specification and status reconciliation

Selected 2026-10-27 on `codex/core-news-design`, based on live main `3f1effd`.
This supersedes WP-CORE-DESIGN and the earlier documentation-only framing.
Scope: reconcile backend and desktop definitions/status/evidence, core design and
technical specifications, desktop architecture/requirements, both roadmaps,
README, issue disposition and document navigation. Runtime coding is paused.
Prerequisites: recovered original roadmap, current code/history, existing evidence
and open issues; no production access or paid calls.

Acceptance checklist:

- [x] One authoritative backend sequence and one desktop sequence; original IDs
  mapped unambiguously without erasing history.
- [x] Every historical package has scope, implementation/merge evidence, acceptance
  status, current obligations and next action; unknowns explicitly bounded.
- [x] Current architecture/configuration/security/backup facts agree throughout;
  integrated news belongs in core design/specification at its actual dependencies.
- [x] README describes the complete intended product; runtime status lives in
  roadmaps/testing/operations, with no unsupported completion claims.
- [x] All known issues have an owner/package/disposition and precise closure gate;
  operator decisions and evidence gaps are retained, not inferred closed.
- [x] Superseded plans are clearly archived; links, generation, specification and
  evidence checks pass; document-only handoff names remaining implementation work.

## Current position and next work

| Track | Implemented history | Current position | Next runtime delivery |
|---|---|---|---|
| Backend | BE-01–45 plus BE-25a have implementation/qualification history; row-specific evidence and waivers apply | BE-46 complete local acceptance passes; PR publication requested; deployment unrequested | No further backend implementation slot assigned; release/platform follow-up retains its existing boundaries |
| Desktop | DC-01–13 and DC-15 merged; later auth/backup/lifecycle changes supersede old behavior | DC-16 merged with BE-44; OI-05/10/11/18 and manual/performance evidence remain | DC-14 correctness/qualification |

No further runtime coding begins before BE-41's documentation acceptance passes.
BE-42 does not wait for unrelated desktop polish or production evidence. BE-43
and DC-15 form one integrated parent delivery; BE-44 and DC-16 form the subsequent
cross-source parent. Both track entries carry the paired acceptance obligations,
so a backend-only child cannot be called a completed integrated feature.

```mermaid
flowchart LR
    B[Existing backend implementations with explicit gaps] --> R[BE-42 ingestion repair]
    A[BE-41 documentation reconciliation] --> R
    A --> D[DC-14 desktop correctness and qualification]
    R --> E[BE-46 Wikipedia and Yahoo Finance enrichment]
    R --> N[BE-43 + DC-15 integrated news]
    N --> X[BE-44 + DC-16 cross-source investigation]
    X --> Q[BE-45 candidate and operator qualification]
    D --> Q
    E --> Q
```

Map-policy decisions remain named blockers in the desktop package,
not reasons to pretend earlier packages were accepted or defer news to an
unspecified after-project phase. Release evidence BE-45 can be collected for a
specific candidate earlier; it is not a prerequisite to starting BE-42.

BE-46 adds both enrichment adapters and the supporting company/shareholder model
as defined in the backend register. It can follow BE-42 independently of agency
access and BE-43/44, with schema compatibility reconciled against whichever lands
first. BE-45 qualifies the selected release candidate, including BE-46 if present.

## Review and handoff rules

One full selected parent per session/branch/PR, with checklist and actual
prerequisites before coding. Preserve incomplete obligations and concrete blockers
across interruption/compaction. Handoff maps behavior to acceptance and names
unmeasured evidence. Shared invariants use shared coverage; distinct tests need a
reason. After the first three subsequent delivery PRs compare implementation,
validation and merge latency separately and investigate CI growth/copying/repeated
corrections immediately. Do not fix process problems by shrinking packages.

Implementation, candidate verification, live/model measurement and production
release are separate claims. OPEN_ISSUES contains immutable history plus a current
status index; the two roadmaps own package placement, not duplicate issue closure.

## BE-41 handoff — documentation acceptance satisfied for PR review

All six checklist items above are satisfied: the BE/DC registers map every
historical ID and acceptance boundary; BASELINE_AUDIT and archived definitions
support the implementation evidence; core/desktop specifications and README are
reconciled; OPEN_ISSUES current index assigns every issue; C1–C9, regeneration,
links, archive preservation and focused guard validation pass (VERIFICATION.md).
The only code edits are the documentation renderer/checker and two regression
tests for documentation integrity. Runtime, fixtures, ontology and containers are
unchanged. Changes are prepared for PR publication; no new implementation was started.

No documentation blocker remains. BE-42 repairs OI-19..22; DC-14 retains its
semantic/map-policy/manual qualification obligations. Provider/corpus selection,
measured-model and production/review evidence are still explicit future blockers,
not hidden partial children of this completed documentation package. Current
root-unit and desktop-unit results do not certify them or the entire product.


## Three-delivery workflow review — 2026-10-29

The first three full packages after the delivery contract are BE-41 (PR #7),
BE-42 (PR #9) and BE-43/DC-15 (PR #10). PR #8 was the separately requested BE-46
planning delivery, not a partial runtime implementation. Their tracked checklists
and verification records retain full parent scope and named external boundaries;
BE-43 includes its paired desktop obligation rather than a backend-only handoff.

Comparable local validation durations in VERIFICATION: BE-42 root units 136.33s
and graph integration 273.75s; BE-43 root units 134.45s and graph integration
277.20s. These observations show no sustained suite-time growth over that pair;
BE-41's documentation checks have a different scope. Implementation effort and
PR/merge waiting were not measured independently, so no implementation/merge
latency comparison is claimed. Hosted required-status evidence remains OI-23.

BE-44 remains one full parent including DC-16. Its fixture-isolation and API
archive-mount corrections were addressed within the package with direct regression
checks and a newly frozen final candidate, rather than smaller delivery packages.
Shared invariant coverage remains in the existing contracts, and new tests target
distinct failure or behavior boundaries. Continue recording exact source/suite
results and separate implementation, validation and merge measurements when
available; do not invent elapsed engineering effort from test durations.

## BE-45 workflow follow-up — 2026-10-29

Read-only GitHub API evidence now separates hosted validation from PR-open-to-merge
elapsed time. PR #9 was open 13m01s, PR #10 7m34s and PR #11 23m14s. These are
calendar intervals, not active engineering effort. BE-44's hosted PR run
40824901246 took 6m59s overall; offline and graph jobs began together on distinct
runners and took 3m15s and 6m50s respectively. Its aggregate succeeded at 05:49:03
UTC and merge occurred at 06:05:14 UTC, a subsequent 16m11s interval. Main smoke
run 40827109504 took 27s and skipped full lanes as intended. No branch-protection
configuration or hosted execution of the unpublished BE-45 candidate is inferred.

The longer BE-45 recovery test now validates actual dump loading and known data
instead of only dump creation, a distinct recovery failure mode that justifies
its cost. Eight new unit cases cover false-green JUnit, source identity/drift,
failed-run reporting and evidence-directory reuse. No runtime package was split
to reduce validation time, and no fixed test count is an acceptance target.

Publication authorization (2026-10-29): after complete local BE-47 acceptance,
the user explicitly requested preparing and opening a PR for this session's work,
authorizing staging, commit and push. The qualified runtime/test/tool/reference
source fingerprint is unchanged. Merge, deployment and live ingestion remain separate.
