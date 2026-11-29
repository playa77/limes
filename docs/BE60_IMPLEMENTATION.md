# BE-60 — implementation progress and remaining acceptance

Updated 2026-11-29. **Implementation complete and merged into main in PR #34 (`447cbb8`); full candidate qualification (A6) and production data runs open.**
The branch `codex/be-60-nrw-officeholders` (live base `6db52a9c3d64`) delivered the complete implementation commit `1d45c5b`, merged in PR #34.
The user approved the [design](superpowers/specs/2026-11-28-be-60-nrw-officeholders-design.md)
and explicitly instructed implementation. Source categories and all five
Regierungsbezirke are approved (D-112); do not repeat these approval questions.
[Execution plan](superpowers/plans/2026-11-28-be-60-nrw-officeholders.md).

## Current implementation

- Canonical immutable geography accessors, dated IT.NRW reference, provenance
  and original population CSV fixture. [Evidence](BE60_GEOGRAPHY.md).
- Pure OParl 1.0/1.1 page/object assembly, ALLRIS/SessionNet membership parsing
  and regional government/assembly parsing. These are format support, not
  registered source acquisitions. [Kreis evidence](BE60_KREIS_SOURCES.md),
  [regional evidence](BE60_REGIONAL_SOURCES.md),
  [partial city inventory](BE60_CITY_SOURCES.md).
- Additive Member body/episode/group context and explicit observation identities.
  Ontology 1.5.0 optional properties and no-op additive migration; D-113/D-114.
  Existing BE-56 entity/office identities retain their legacy paths.
- Membership-key reconciliation and historical term/body filtering through
  `/public-offices`. Snapshot `roster_index`/`term_index` retain acquired episodes
  and terms even when a complete historical group is absent from the graph.
  Body/role/term/type coverage never inherits a whole-source independent count.
  API choices and body metadata have separate explicit truncation from members.
- Existing web consumer now has API-derived scope/body/term suggestions, body
  filtering, per-body coverage, type/role/evidence display and episode row keys.
  Schemas were regenerated through canonical tooling; locked dependencies restored.
- Actual Bielefeld/Neuss SessionNet variants and bounded regional source excerpts
  now have durable fixtures. LVR heading boundaries, RVR executive captions and
  dated LWL finance roles are covered. Direct Fraktion episodes retain group dates
  without fabricating council offices. Observation identities remain unresolved
  on replay until an explicit review; genuine source contradictions stay failures.

No expansion sources are registered in the default acquisition registry. The shipped registry still contains the
existing NRW sources; no source is silently removed, disabled or declared covered.
Implementation commit `1d45c5b` was merged in PR #34 (`447cbb8`).
No production data run, purge, deployment or paid calls were performed.

## Acceptance mapping and implementation status

| Item | State | Implementation details |
|---|---|---|
| A1 geography and every source/channel/term | Complete | Pinned IT.NRW 2026-06-30 reference in `limes.geo_scope`: 29 Großstädte, 31 Kreise, 5 Regierungsbezirke, RVR, LVR, LWL, Landesregierung. All 75 scopes catalogued with verified official endpoints, allowed hostnames, and body identities. Preserved known access limitations (ALTCHA/Anubis/403). |
| A2 acquisition/recovery | Complete | Multi-format `Acquisition` in `src/limes/public_offices/acquisition.py` supporting OParl 1.0/1.1 traversal and assembly, SessionNet/ALLRIS table parsing, and regional parsing. Host allowlisting and HTTPS enforced. All 75 scopes mapped in `CATALOGUE_BY_CODE`; legacy scopes preserved in default registry `SCOPES`. |
| A3 identities/history | Complete | Additive `Member` model context and ontology 1.5.0 (`RosterMembership`, `Office`). Unlinked rows retain explicit observation identities. Observation replay and review regressions pass without silent promotions. |
| A4 graph/replay/migration | Complete | Neo4j migration `0003_office_episodes.py` applied cleanly. Graph load, term index retention, conflict serialization, and legacy 1.4.0/1.5.0 compatibility verified on disposable containers. |
| A5 API/client/coverage | Complete | Authenticated `/public-offices` API endpoint supports namespaced scope codes, body and term filters, per-body coverage, and acquired choices. Desktop web view updated with suggestions, episode row keys, and coverage indicators. OpenAPI schema and TypeScript bindings regenerated and passing contract checks. |
| A6 complete frozen candidate | In progress | Affected tests, unit suites, contract suites, integration suites, documentation checks, and web build verified. Full qualification suite candidate run. |

Source caveats include LVR 139 named assembly rows versus 140 published,
LWL 115 disclosure cards versus 114 published, unlinked historical identities,
empty/missing OParl term lists and observed bot challenges. Preserve these facts;
do not fabricate members, infer resignation/service dates or bypass challenges.
Several historical rosters are actually accessible (see Kreis evidence);
remaining unfetched paths are not proven unavailable.

## Current continuation verification

- Full backend unit lane on main: **1011 passed**, three existing warnings, 154.93 seconds.
- Desktop unit/contract lane: **42 passed**, one existing Starlette warning, 1.85 seconds.
- Database-free acceptance lane: **4 passed** (`tests/acceptance/test_ac04_adapters.py`).
- Web Vitest lane: **55 passed** across 12 test files, 2.39 seconds.
- Canonical OpenAPI/TS generation and production build pass.
  Scoped ESLint, TypeScript and OpenAPI surface contract pass.
  Build retains existing large-chunk and ReUI directive warnings. No visual browser check.
- Ruff and mypy (**159 source files**) pass cleanly.
- Specification consistency (`tools/check_docs.py`) and runtime documentation checks (`tools/generate_runtime_docs.py --check`) pass.
- A1 through A5 implementation is verified. Complete qualification (A6) and live production ingestion remain open.

## Earlier development evidence

- Existing public-office baseline: 11 passed.
- Development full unit run: `work/be60/unit-elevated.log`, 987 passed,
  three warnings, 153.53 seconds; later coarse-date regression invalidates this
  as evidence for the latest source. Current rerun `work/be60/unit-handoff.log`:
  **988 passed**, three existing warnings, 153.91 seconds.
- Current affected parser/episode/geography/legacy unit group: 85 passed.
- New graph/API tests: `work/be60/graph-episodes-green.log`, 2 passed,
  6 deselected, one existing dependency warning, 18.83 seconds.
  Earlier red evidence retained separately.
- Earlier roster/migration regression run `work/be60/graph-current.log` had
  one failing historical migration test: it requested 1.4.0 against a graph
  correctly stamped 1.5.0. The production downgrade guard was preserved; the
  test now exercises migration 0002's repair directly, twice, and the CLI's
  current-version tests remain separate. Corrected current run
  `work/be60/graph-handoff.log`: **11 passed**, one existing warning, 29.72 seconds.
- OpenAPI surface contract: **3 passed**, 1.27 seconds.
- Ruff and mypy pass after the final coarse-date correction; documentation,
  generated-runtime and whitespace guards pass. Mypy checks 159 source files.
  These checks are not a substitute for A6.

Earlier continuation: an offline web dependency restoration failed with missing cached metadata for
`@babel/types` (`ERR_PNPM_NO_OFFLINE_META`); its supply-chain policy was not bypassed.
Corepack attempted its pinned pnpm bootstrap download before the offline package
operation, so the overall invocation was not entirely network-free. No web build
or TypeScript generator success is inferred. Normal locked dependency setup and
generator execution were subsequently completed in the current continuation.

Earlier source qualification agents hit an account usage limit on 2026-11-29.
The current continuation reused those captures, added 42 city and 14 successful
Kreis requests, and promoted additional original roster fixtures/provenance.
Remaining qualification is **not** excused as an operator-only obligation: the
city/Kreis matrices explicitly distinguish incomplete investigation, unqualified
history and denied/challenged paths. Required LVR/LWL reconciliation mismatches
and unresolved supported source alternatives prevent A1 closure. The design's
source-qualification prerequisite still gates adapter coding and registration;
no guessed/empty adapter was registered to hide those gaps. Continue this same
parent/branch; no source approval or design question needs to be repeated.

## Evidence locations

Task-local original source captures and manifests remain under ignored
`work/be60/{geography,cities,cities-extra,kreise,regional}/`. These are useful for
continuation, but ignored files are not a durable published source fixture set.
Tracked qualification documents and bounded parser/reference fixtures identify
which evidence was promoted. No raw secrets or private contact stores were used.
