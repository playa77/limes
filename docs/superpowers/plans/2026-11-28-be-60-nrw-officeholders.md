# BE-60 NRW officeholders implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver the complete BE-60 officeholder scope with historical terms,
dated evidence and per-body coverage through the existing LIMES pipeline.

**Architecture:** Extend public offices with shared OParl parsing and qualified
official-page mappings. Separate people, bodies, roles and membership episodes;
reuse the archive, structured ingestion, identity resolver and API/client.

**Tech Stack:** Existing Python 3.12/3.13, Pydantic, httpx/lxml, Neo4j and React.

**Spec:** [Approved design](../specs/2026-11-28-be-60-nrw-officeholders-design.md).

## Global constraints

- One complete parent BE-60 on `codex/be-60-nrw-officeholders`.
- NRW selected at source; acquisition history starts 2020-01-01 inclusive UTC.
- Both 2020 and September 2025 municipal council terms; unknown dates stay unknown.
- All 31 Kreise, RVR/LVR/LWL, Landesregierung and five Regierungsbezirke required.
- No new dependency/service, private contact collection or paid calls in tests.
- Preserve existing `nw`/`bt`/`br` identities and archived assertions.
- No staging, commits, publication, deployment or production ingestion authorized.
- Source qualification precedes adapter coding; unavailable required sources remain blockers.

## Review focus

- One person in multiple offices must retain each mandate without ID collisions.
- Historical acquisition today must not falsely assert current service.
- Incomplete or changing pagination must not certify a complete snapshot.
- Cross-provider hosted links must be explicitly qualified, including redirects.
- A jurisdiction aggregate must not hide a missing body, role or council term.

## Task 1: qualify geography, sources and environment (A1)

**Files:** `src/limes/reference/` dated reference data,
`docs/BE60_SOURCES.md`, `tests/fixtures/public_offices/be60/` qualified raw
captures/manifests. Record package decisions in `DECISIONS.md` and linked ADRs.

**Interfaces:** Produce a jurisdiction/channel matrix with official discovery
URL, selected endpoint, format, allowed origins/paths, role/term mapping,
counts/sets, usage terms and raw hashes. Produce the canonical eligible AGS set
from dated IT.NRW data for `limes.geo_scope` consumption in Task 2.

- [ ] Establish canonical frozen `venv/`; verify Docker service access.
- [ ] Qualify a dated IT.NRW population reference and all required source channels.
- [ ] Capture bounded representative raw fixtures for every mapping and term;
      record unavailable fields/terms and completeness evidence without inference.
- [ ] Run existing public-office unit tests as a baseline.

## Task 2: additive roster identities and history (A3/A4)

**Files:** `src/limes/geo_scope.py`, `src/limes/public_offices/models.py`,
`normalization.py`, ontology and additive migration; affected unit/graph tests.

**Interfaces:** Extend `Member` additively with body identity/name, term and
episode identity; legacy defaults preserve old serialized snapshots. Keep
`normalize_snapshot(adapter, raw, snapshot) -> NormalizedRecord`. New office
identities include scope/body/role/term; person identities exclude episode IDs.

- [ ] Write regressions for two bodies/roles per person, repeated service after
      a gap, historical observation today and legacy identity preservation.
- [ ] Run each regression and observe the relevant missing-behavior failure.
- [ ] Implement only the additive model/normalization/ontology changes needed;
      record exact schema/version/migration decisions before code.
- [ ] Run affected unit tests and disposable-graph load/replay/migration tests;
      require stable legacy IDs, distinct episodes and retained contradictions.

## Task 3: qualified acquisition and registration (A2)

**Files:** catalogue/acquisition, focused OParl and official-page parser modules,
`src/limes/sources/public_offices.py`, registry/composition; affected tests.

**Interfaces:** Retain `Acquisition.acquire(scope) -> Snapshot` and ordinary
structured adapter fetch/normalize. Catalogue describes qualified named NRW
scopes and allowlisted discovery/roster links from Task 1; registry owns adapter
registration, composition owns dependencies.

- [ ] Write failing fixture regressions for embedded/linked membership joins,
      2020/2025 term discovery, malformed/missing references and layout changes.
- [ ] Add failure regressions for pagination cycles, inconsistent snapshots,
      byte/page/time bounds, off-origin redirects and failed resumed jobs.
- [ ] Implement bounded archived transport, per-provider pacing and explicit
      retry totals; reuse existing archive and durable progress controls.
- [ ] Qualify every matrix row through actual fetch/archive/normalize fixtures;
      assert no missing term/body is accepted as complete and no private contact
      data enters normalized graph fields.
- [ ] Register only qualified approved scopes; run shared source/ingestion guards.

## Task 4: API, coverage and existing consumer (A5)

**Files:** `src/limes/public_offices/service.py`, public-offices router/models,
desktop API mirrors, `desktop/web/src/views/public-offices-view.tsx`, tests.

**Interfaces:** Extend `read_offices` and `/public-offices` additively with body
and dated-term selection; preserve existing filters. Expose per-body/role/term
episode-set coverage, people counts and explicit truncation through shared models.

- [ ] Write failing API/graph regressions for historical-term results, partial
      sub-body loads, stale/failed scopes and timezone/auth/bound checks.
- [ ] Implement bounded reads and reconciliation without acquiring data.
- [ ] Write client regressions for API-supplied choices, role/body/term/evidence,
      missing coverage and errors, then update the existing public-office view.
- [ ] Run affected backend/desktop and web tests plus type checks; no desktop
      geography or ontology literals.

## Task 5: integrate and qualify complete parent (A6)

**Files:** contracts, source scope, roadmaps, CHANGELOG, VERIFICATION and linked
ADRs; generated runtime docs only through `tools/generate_runtime_docs.py`.

**Interfaces:** Consume the completed source matrix and A1–A5 evidence; produce
an unchanged candidate source manifest and acceptance mapping with external
population obligations separate from local implementation acceptance.

- [ ] Reconcile active specifications, scope/decisions and operator migration
      instructions; preserve all unrelated open obligations.
- [ ] Run affected checks/shared guards, then one authoritative unchanged
      `venv/bin/python tools/qualify.py --output work/be60/<new-candidate>`.
- [ ] Obtain a whole-branch independent review; fix relevant findings with
      regression evidence and repeat checks invalidated by fixes.
- [ ] Inspect final Git state and report A1–A6 results, files, limitations,
      branch and unchanged commit/push status. Do not claim a completed parent
      while a required source, term or verification lane is blocked.

## Execution record

The user approved the design and explicitly instructed implementation on
2026-11-28. Execute in this session without another plan-approval prompt.
Independent source qualification may run concurrently under the
dispatching-parallel-agents skill; keep domains, hosted quotas and output paths
separate. Product changes follow the dependent task order above.
