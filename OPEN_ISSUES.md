# OPEN_ISSUES.md — LIMES evidenced open-issue ledger

## Current BE-60 disposition — 2026-11-29

**Implementation complete and merged in PR #34; candidate qualification open.**
[BE-60 implementation](docs/BE60_IMPLEMENTATION.md) delivered on branch `codex/be-60-nrw-officeholders`
and merged into `main` in PR #34 (`447cbb8`, commit `1d45c5b`). Geography (`limes.geo_scope`),
multi-format acquisition (OParl, SessionNet/ALLRIS, regional portals), additive roster identities & ontology 1.5.0
episodes, disposable-graph load & replay, authenticated `/public-offices` API expansion, and desktop web client
are implemented and verified. All 75 scopes are catalogued in `CATALOGUE_BY_CODE` with verified endpoints and
host allowlists. Known external access barriers (ALTCHA, Anubis, HTTP 403) and source discrepancies (LVR 139/140,
LWL 115/114) are preserved and documented without guessing or bypassing.
Full candidate qualification (A6) and production data runs remain open; no production data run or deployment was performed.

## Current geographic-scope disposition — 2026-11-17 (BE-59)

[The NRW scope contract](docs/NRW_SCOPE.md) narrows the product to
Nordrhein-Westfalen (D-107) and supersedes BE-58's every-source rule. OI-36's
Germany/EU-scale corpus blockers (TED package history, FSD availability, OSM
capacity at national scale, complete ingest) are re-scoped: they now apply to the
NRW source set, whose volumes are ≈76k TED result notices and ≈44k GLEIF records
rather than EU-wide corpora. A complete NRW ingest, freshness measurement and
deployed-graph reconciliation (removing or retaining non-NRW data already loaded
in an operator graph) remain operator obligations; no purge, ingest or deployment
is performed or claimed.

### Closed — OI-37 NRW state law has no documented machine interface

Gesetze im Internet (federal law) is retired. recht.nrw.de offers no documented
API or bulk export. Per the user's direction (2026-11-17, "if there is no
documented interface, you build one"), `recht_nrw` builds it on the portal's
public, robots-permitted pages: sitemap discovery, one newest version page per
law, serial requests at ≥1 s, `LegalAct`/`ADOPTED`/`AMENDS`/`REPEALS` mapping.
The internal search backend is not used. Evidence:
`venv/bin/python -m pytest tests/unit/test_recht_nrw_adapter.py -q` on recorded
pages (D-109). Remaining limits: unlinked change clauses and law full text are not
loaded.

### Closed — OI-38 BE-59 graph-backed lanes not executed in the delivery environment

The delivery environment lacked Docker, so the graph lanes first ran in PR CI.
Its initial runs exposed five stale test expectations (no product defect), fixed
on the branch. Evidence: GitHub Actions run 44090721561 on head `6b491bea8bff`,
job `graph`: `tests/integration` 186 passed; `tests/acceptance` 85 passed;
`desktop/tests/integration` 2 passed; `test_runtime_stack.py` 1 passed; `offline`,
`web` and `candidate-check` succeeded. Re-run: the CI `graph` job on the PR head.

## Current source-scope disposition — 2026-11-12 (BE-58)

[The approved source contract](docs/SOURCE_DATA_SCOPE.md) starts acquisition
history at 2020-01-01 and retains every source, including OffeneRegister and all
current snapshots with older internal facts. No source is disabled. Historical
BE-57 inventory/measurement evidence remains historical, not an acquisition target
for pre-2020 editions. Scope-specific completeness requires fresh qualification;
existing OI-36 source/corpus/freshness blockers remain open within the new scope.
A1–A6 implementation acceptance is supported by the full frozen candidate in
[VERIFICATION](docs/VERIFICATION.md). No production acquisition, archive purge or
deployed graph reconciliation is performed or claimed by this implementation.

## Current ingestion disposition — 2026-11-10 (OI-36 / BE-57)

**Full corpus ingestion is a product blocker.** Previous local automated release
qualification does not establish ingestion readiness. The interrupted first-run
record exposes misleading full-load scope, non-resumable ceilings/replay and
partial-source success. [BE-57 acceptance and every-source audit](docs/CORPUS_INGESTION_RELIABILITY.md)
record the repair, live sample boundaries and required full-corpus reconciliation.
FSD current export acquisition and live OSM capacity remain blockers. Historical
updates and actual complete ingestion/catch-up require evidence; these are
engineering obligations, not failures excused as operator-only availability.
The TED search-index total excludes archive history (January 2011 returns zero
while its official package contains 32,511 notices); use package inventories for
full-corpus reconciliation. No complete production ingest, freshness measurement,
deployment or restart is claimed.

Ledger mechanics: append-only; ids are never renumbered; an item leaves only
through a `Closed` section carrying a re-runnable evidence line. "Resolved"
means evidenced, not asserted — a bare "done" is not a closure. Design-level
deferrals stay in the roadmap with revisit triggers; this file is the
operational list and is expected to reach zero.

Current testing-phase constraints are in `AGENTS.md` and `docs/TESTING_PHASE.md`.
They supersede the initial operator-envelope/no-model-id restrictions. Tests never
make paid calls; existing secrets remain private. No staging, commits, pushes,
merges or deployment without explicit instruction. Production/co-tenant operations
are outside implementation scope. Snapshot and issue rows below are historical
records; subsequent evidence/closures are appended without erasing them.

## Final current-release disposition — 2026-11-10

This index supersedes the earlier OI-35 blocked snapshot below. Re-runnable receipts,
source identity and complete lane commands are in [VERIFICATION](docs/VERIFICATION.md)
and [CURRENT_RELEASE_READINESS](docs/CURRENT_RELEASE_READINESS.md).

### Closed — OI-35 executor qualification and local configuration access

`venv/bin/python tools/qualify.py --output work/readiness/<new-candidate>` passes
all six pytest lanes (1,335 cases, zero failures/errors/skips), 48 web cases and
all static guards on the unchanged final-10 source. Final source manifest/report:
`work/readiness/candidate-final-10/`. Both Chromium gates pass: 22 real-renderer
fixture scenarios and 24 scenarios through the exact three qualified images,
including confirmed physical backup, one POST across route remount, dump and
API/database/global-health recovery. No page errors, external calls or credential
leaks are observed. Existing disk capacity is unchanged; no gate is waived.

The user explicitly approved service configuration access including secrets and
local restart. Service-group access is verified as UID/GID 7474 for API/worker;
all three restored services report healthy on the qualified images. All original
named volumes and configuration are retained. Evidence:
`work/readiness/restored-local-environment.json`. Earlier approval rejections,
storage failures and failed candidates remain historical evidence below.

OI-34 now additionally has real-stack automated web backup/recovery evidence.
Manual human click-through, reference-hardware rendering/latency and administrator
deployment observations remain open, as do previously recorded live ingestion,
coverage and extraction-quality obligations. These are not inferred from fixture
success. The current candidate is ready to start the requested human testing.

## Current-release readiness addendum — 2026-11-09

This addendum supplements the current disposition below without replacing historical
evidence. Current release implementation audit and repair mapping:
[CURRENT_RELEASE_READINESS](docs/CURRENT_RELEASE_READINESS.md).

| Issue | Current state | Owner/package | Remaining obligation or closure evidence |
|---|---|---|---|
| OI-35 | Current candidate blocked by executor storage and local configuration access | BE-45 / DC-17 + operator | Full final-5 passes 1,332 pytest cases, 46 web tests and static guards; runtime-stack image build fails with confirmed VFS ENOSPC. A separate 22-check Chromium fixture session passes. Run complete candidate on sufficient disk; repair pre-existing API/worker config access only after explicit approval, then observe the live web/backup flow. Automatic review rejected persistent ACL access including secrets; no ACL changed. Exact source and failed evidence remain in VERIFICATION. |
| OI-34 | Automated fixture-browser evidence added; live/reference evidence still open | DC-17 / operator | All 15 routes plus graph rendering/selection and deep-link reload pass in real Chromium with fixture responses. This does not close the manual live-stack, reference-hardware, deployment or web-backup observation obligations below. |

### Closed — DEFECT-PA1-R1 test isolation

The ingestion-test assignment under `docs/next-version/` concerns current merged
PA-1 behavior. Reproduction and fix: fresh disposable graph before composition
provisioning. Re-run:
`venv/bin/python -m pytest tests/integration/test_pipeline_run_structured.py tests/integration/test_composition_root.py -q`.
Before: 1 failed/13 passed. After: 14 passed. Full final-5 graph integration also
passes all 185 cases. Production downgrade rejection is unchanged. This closes
that test defect, not live ingestion readiness or OI-35.

## Current disposition — 2026-11-09 (DC-17 web desktop implementation)

This index supersedes the desktop wording of the 2026-11-04 section below;
package placement stays [backend](docs/BACKEND_ROADMAP.md) and
[desktop](docs/DESKTOP_ROADMAP.md). D-99 retires the PySide6/QWebEngine
desktop for the ReUI web client plus launcher (DC-17).

| Issue | Current state | Owner/package | Remaining obligation or closure evidence |
|---|---|---|---|
| OI-34 | DC-17 implemented; full local candidate passed; external web-desktop evidence open | Agent + DC-17 / operator | Full candidate `work/dc17/candidate-final-5` passes all lanes: unit 1,012, desktop 42, integration 185, acceptance 85, desktop-integration 2, runtime-stack 1 (zero failures/errors/skips) plus the web lane (tsc, vitest, eslint, build) and all static guards (recorded in VERIFICATION, source SHA 35288c81…99a56). Open: a manual browser session against a live stack (click-through, network/map/timeline rendering on reference hardware, launcher-to-search latency), administrator deployment observation with the built bundle, and the transfer of AC-DC-5's dump/health observation to the web backup flow. The retired stack's REF-DC-1/DEP-DC-1 evidence stays bound to PySide6 in DESKTOP_QUALIFICATION. |

All other rows' current state remains exactly as recorded in the 2026-11-04
disposition below; nothing there is closed or reopened by DC-17.

## Prior disposition — 2026-11-04 (BE-52 local acceptance; BE-45 waiver retained)

Superseded as the current index by the 2026-11-09 section above (desktop
ownership only); its wording is retained without erasing evidence.

This index supersedes the status wording in the historical inventory below, without
erasing its evidence. Package placement: [backend](docs/BACKEND_ROADMAP.md),
[desktop](docs/DESKTOP_ROADMAP.md). “Closed” requires the evidence in the dated
closure sections; “open” is not a statement that every old symptom still exists.

| Issue | Current state | Owner/package | Remaining obligation or closure evidence |
|---|---|---|---|
| OI-33 | BE-55 locally accepted; external coverage open | BE-55 / operator | [Recovery contract](docs/GDELT_BACKLOG_OSM_LEAVES.md): all six items pass; 1,355 frozen candidate cases including runtime stack. Checkpoint-anchored GDELT submissions and durable OSM failed leaves. Deployed historical gap anchor and live nationwide acquisition remain operator evidence, never inferred from tests. |

| OI-32 | BE-54 locally qualified; live conformance open | BE-54 / operator | [Geometry acceptance](docs/EXTRACTION_SPAN_GEOMETRY.md): observed item 1 overflow; versioned generation bounds retain deterministic rejection. Full candidate passes 1,350 cumulative cases. Operator must pin 1.2.0, redeploy and measure feeds. |
| OI-31 | BE-53 locally implemented and qualified; operator coverage open | BE-53 / operator | [Policy and acceptance](docs/OSM_TRANSPORT_POLICY.md): dead feed removed; OSM timeout/mirrors/bounded transport splits; 1,348 integrated candidate cases pass including runtime stack; standalone independence was also qualified before PR #21 merged. Live capacity and extraction quality remain open. |
| OI-30 | BE-52 locally accepted; external measurement/ownership open | BE-52 / operator | [Acceptance](docs/INGEST_SOURCE_REPAIR.md) and [candidate](docs/VERIFICATION.md): 1,337 passing cases, including runtime stack. Partial feeds/checkpoints, ontology conformance and attempt diagnostics verified with mocks/disposable graph; update explicit pins to 1.1.0. Deployed quality, upstream availability and dead-URL ownership remain open. |
| OI-29 | Implemented; supplied embedding probe passed; historical candidate failed | BE-51 / Hermes deployment | [Acceptance](docs/EMBEDDING_CREDENTIALS.md): dedicated credential, no fallback, role pricing and guardrail diagnostics; 1,327 cases pass, runtime-stack creation fails with confirmed executor disk exhaustion. The supplied 4ef67c8 VPS report observes a successful embedding probe; feeds still failed. BE-52 now qualifies the current descendant on a larger runner; the original frozen BE-51 report remains failed. |
| OI-28 | Adaptive acquisition; BE-53 transport implemented, live capacity open | BE-49/BE-50 | [BE-50 adaptive follow-up](docs/OSM_ADAPTIVE_ACQUISITION.md); [BE-49 acceptance](docs/INGEST_THIRD_RUN_REPAIR.md): Wikidata action and bounded resumable OSM acquisition repaired; 1,315 candidate cases pass, runtime-stack container creation fails with reproduced executor disk exhaustion. BE-52 qualifies the current descendant on a larger executor; the original frozen reports remain failed. BE-53/OI-31 resolves transport policy locally; live capacity and legacy migration remain open. |
| OI-27 | Implemented; current descendant qualified in BE-52 | BE-48 | [Repair mapping](docs/INGEST_RERUN_REPAIR.md): wire-array schema, feed continuation/RSS, Retry-After and strict XML controls; unit/acceptance/desktop checks pass; backup passes after cleanup; runtime-stack wheel extraction fails with confirmed disk exhaustion. BE-52 passes full qualification for the current descendant on a larger executor; the original BE-48 report remains failed. Supplied third-run operator evidence reports healthy deployment and a successful Transparency Register load; full isolated candidate qualification still requires a passing run. |
| OI-25 | Closed — complete local BE-47 acceptance | BE-47 | Final frozen candidate-3: all five suites/shared guards pass with no source drift. Current formats, archive manifests/API, identity compatibility and failure/checkpoint regressions have direct evidence below; production success is unclaimed. |
| OI-26 | Open — external source availability | Operator/upstream | Bounded probes observed FSD HTTP 500, a tiny Overpass timeout, and empty XML for two TED award links. Require compatible current responses or explicit failed-source/record outcomes when acquiring; never infer coverage from retry code or mocked tests. |
| OI-01 | BE-45 operator-evidence gate waived (D-84); unmeasured | Operator | Actual deployed revision/configuration remains unknown; no inferred deployment |
| OI-02 | Closed | DC-12 | 2026-10-07 Closed with evidence: 2 integration cases; no new deployed smoke claim |
| OI-03 | BE-45 operator-evidence gate waived (D-84); unmeasured | Operator | Actual production smoke remains unobserved; disposable qualification is separate |
| OI-04 | Closed | BE-37/38 superseding runtime | 2026-10-07 Closed with evidence; loopback/HTTPS/tunnel docs and drift checks |
| OI-05 | Open missing original review trail (HIST-DC-1) | Original record owner + DC-13/14 | Current bounded re-review in DESKTOP_QUALIFICATION; original still absent; unknown 18 findings are not declared closed |
| OI-06 | Closed | DC-03 | 2026-10-07 contract-suite evidence: keyword typo corrected |
| OI-07 | Closed | DC-02 | 2026-10-07 unit evidence: dead timeout removed |
| OI-08 | Closed | DC-06/09 | 2026-10-07 unit evidence: unused expansion bookkeeping removed |
| OI-09 | BE-45 operator-evidence gate waived (D-84); unmeasured | Operator | No production revision/image observation is claimed; zero tags is not itself a defect |
| OI-10 | Closed in DC-14 candidate | Agent + DC-14 | D-86 and dated closure below; self-both direction retention, full suffix refill and submitted-chain validation |
| OI-11 | Closed in DC-14 candidate | Agent + DC-14 | D-86 selects a conforming coordinate-only map; no external tiles, requirement unchanged; actual render/request evidence below |
| OI-12 | Closed | DC-02 | 2026-10-07 parity evidence; current test covers top-level query/neighbors |
| OI-13 | Closed | DC-12 | 2026-10-07 integration evidence: dynamic sys import corrected |
| OI-14 | Closed implementation; hosted status separate | BE-37/39, BE-45 | CI workflow exists; historical no-CI statement is obsolete, configured required-status evidence remains OI-23 |
| OI-15 | Closed | BE-01 | Canonical venv documented and commands executed; 2026-10-07 closure |
| OI-16 | Closed in BE-41 | Agent/documentation | Original desktop plan archived, old path becomes a pointer, desktop roadmap is authoritative; source preserved |
| OI-17 | Closed | BE-37/38 | C8/runtime-doc guards reject publication/auth/configuration drift; 2026-10-07 evidence |
| OI-18 | Closed in DC-14 candidate | Agent + DC-14 | Bundled-resource WebEngine guard plus API origin boundary; deliberate forbidden resources rejected on all three actual pages |
| OI-19 | Closed in BE-42 candidate | Agent + BE-42 | 2026-10-28 direct closure below: Official URL/ZIP/61-column TSV with compressed/expanded/member/row bounds; upstream fixture and real graph/API test |
| OI-20 | Closed in BE-42 candidate | Agent + BE-42 | 2026-10-28 direct closure below: Independent channels, collision-free identity, gate/cache/empty/failure/retry/reextract graph scenarios |
| OI-21 | Closed in BE-42 candidate | Agent + BE-42 | 2026-10-28 direct closure below: Archive/member/row/event/export/report/time provenance survives graph/API; no synthetic document; text explicitly unavailable |
| OI-22 | Closed in BE-42 candidate | Agent + BE-42 | 2026-10-28 direct closure below: GeoNames FIPS conversion, types 1–5, finite coordinate bounds, fractional slot ceiling and explicit workload limits |
| OI-23 | Repository and hosted execution verified; protection evidence waived/unverified | BE-45 | PR run 40824901246 and main smoke 40827109504 pass; protection API returns 403; D-84 waives operator-evidence gate, not a claim that protection is configured |
| OI-24 | Bounded candidate evidence; external reference/deployment evidence remains | Agent/operator + DC-14 | BE-45 recovery observations retained; DC-14 direct matrix in DESKTOP_QUALIFICATION; REF-DC-1/DEP-DC-1 unavailable, production/model/reference claims remain unmeasured |

The documentation reconciliation can close while these implementation/operator
obligations remain open. It cannot close them by changing labels or accepting
unmeasured goals. Actual coding remains gated by BE-41's documentation acceptance.

## Historical inventory and evidence

Snapshot (every row from the command that produced it; run 2026-09-16):

| Fact | Command | Value |
|---|---|---|
| Local HEAD | `git log --oneline -1` | `ad42871` "docs sweep" (2026-09-10) |
| HEAD vs origin/main | `git rev-parse HEAD origin/main` (local refs only, no network) | equal — `ad428713a75d…` on both; local `main` tracks `origin/main` (`git config branch.main.remote` = origin), so this is last-fetched state |
| Working tree | `git status --porcelain` | clean — no modified, no untracked files (git-ignored caches only: `.mypy_cache/`, `.ruff_cache/`, `.pytest_cache/`, `.superpowers/sdd/…`, `venv/`, `.venv/`) |
| Tags | `git tag -l \| wc -l` | 0 — no tags exist in this repo |
| CI | `ls .github` | no `.github/` directory — no CI workflows at all |
| Compose vs repo state | `git log -1 -- docker-compose.yml docker-compose.override.yml` | both last touched `b38a5df` 2026-08-03 (WP-37/38); `worker.Dockerfile` last touched `1d7ab44` 2026-09-07 |
| Deployed revision | operator-run check | see OI-01 — the command is provided as a row there; agent does not SSH |
| Remote URL (local config) | `git remote -v` | `origin` = https://github.com/playa77/limes (HTTPS only; no `vps` remote configured in this repo) |

---

## Open items

### 1. Contract/correctness

- **OI-01** — The docs' deployment story (local-only, override file removed to
  "promote to a server") has never described the actual deployment, which runs
  on the shared VPS at `/opt/limes` via compose with boot-persistence — and the
  operator ruled 2026-09-15 that the deployment is intentional and the docs are
  the stale side. Evidence: `docker-compose.override.yml:1-6` ("loopback
  publication … Promotion to a server is removal of this file (§13.5)");
  `README.md:13` "not operated as a service … Single operator, local machine";
  `README.md:107` "promotion to a server is removal of the override";
  `docs/LIMES_Design_Document_v2.0.0.md:475` (same claim). The repo contains no
  VPS/deploy docs at all (`grep -rn 'sshpass\|/opt/limes' --include='*.md'`
  → no tracked hits). Repair path: after the operator supplies the deploy
  parameters (path, service unit, deploy date), amend Doc 1 §13.5 + README
  §Operations to describe the actual deployment instead of the override-removal
  fiction, and record the ruling as a DECISIONS.md entry. **Owner: operator**
  (supplies deployment facts), then agent (doc amendment).
- **OI-02** — `desktop/tests/integration/test_full_flow.py` (the desktop
  client's integration flow, AC-DC-1/3) has never been executed: it was written
  in wp-12 and blocked by a sandbox Docker NAT failure that pre-existed on the
  root suite at unmodified HEAD. Evidence: `.superpowers/sdd/2026-09-09-desktop-client/progress.md:81`
  "Integration test written to convention but not executed … must run on
  healthy host"; file last touched at `b66feb5` 2026-09-10
  (`git log -1 -- desktop/tests/integration/test_full_flow.py`); no tracked
  doc records a later green run. Repair path: one operator-authorized run on
  the healthy host — `./venv/bin/python -m pytest desktop/tests/integration -q`
  — and record the result in the ledger's Closed section. **Owner: verify**

### 2. Never-verified behaviour

- **OI-03** — The live/smoke behaviour of the compose stack against the
  deployed VPS revision has never been evidenced inside this repo: the tracked
  docs name `tools/smoke_test.py` as the clean-host bootstrap check
  (`AGENTS.md:38`, `README.md:131`), but no tracked file records a smoke run
  against the deployed revision, and the runtime behaviour of
  `worker.Dockerfile:48` `CMD ["sleep", "infinity"]` idle-container pattern on
  the VPS (post-2026-09-07 deploy, boot-persistent via `limes.service`) is
  asserted only in session notes, not in any tracked artifact. Repair path:
  operator runs the deployed-revision check (OI-01's command) plus one
  documented smoke pass against `/opt/limes`; record both in the ledger's
  Closed section with the command outputs. **Owner: verify**

### 3. Docs/ledger drift

- **OI-04** — `README.md` and the compose override still describe server
  promotion as "removal of the override file", which contradicts the actual
  deployment model ruled intentional on 2026-09-15 (see OI-01); this row stays
  until the doc amendment lands, because the wrong claim appears in two
  independent surfaces that a fresh session reads first. Evidence: same lines
  as OI-01 (`README.md:13,107`; `docker-compose.override.yml:1-6`).
  Repair path: same amendment as OI-01; this row is the tracked-tree marker
  that the amendment is the fix, closed only when both files are edited.
  **Owner: agent** (after operator facts arrive).
- **OI-05** — The workspace ledger `.superpowers/sdd/2026-09-09-desktop-client/progress.md`
  (git-ignored) records the desktop branch "MERGED to main (5ab2d4e) and pushed
  to origin at operator instruction" and 18 `minor (deferred)` review findings
  that live only in the ignored tree — invisible to every future session and
  unclosed in any tracked file. Evidence: `grep -c 'minor (deferred)'
  .superpowers/sdd/2026-09-09-desktop-client/progress.md` → 18; the merge line
  is at the file tail (`## 2026-09-10 — MERGED to main (5ab2d4e) and pushed`).
  Repair path: triage the 18 deferred minors into tracked rows or explicit
  won't-fix notes (the individually evidenced ones are OI-06..OI-09 below);
  do not delete the trail. **Owner: agent**
- **OI-06** — `desktop/tests/contract/test_no_ontology_literals.py:21` pins a
  constant misspelled `CYIPHER_KEYWORDS` (typo inherited from the wp-03 brief,
  cosmetic but now guard-adjacent — renaming it touches a guard test).
  Evidence: file line 21 `CYIPHER_KEYWORDS = (`, used at line 47.
  Repair path: rename to `CYPHER_KEYWORDS` in the same commit that runs the
  contract suite (`make desktop-test`) to prove the guard still holds.
  **Owner: agent**
- **OI-07** — `desktop/src/limes_desktop/api/client.py:31` declares
  `_TIMEOUT = httpx.Timeout(30.0)` which is dead — `__init__` builds its own
  `httpx.Timeout(timeout_s)` at line 42, so the module constant misleads a
  reader about where the timeout comes from. Evidence: lines 31 vs 42 as cited.
  Repair path: delete line 31 in a commit that keeps `pytest
  desktop/tests/unit -q` green. **Owner: agent**
- **OI-08** — `desktop/src/limes_desktop/views/viz/network.py:20,25` maintain
  `self._expanded_ids` which nothing reads — the expansion-merge in
  `apply_neighbors` (lines 30-50) rebuilds the payload from history, so the
  set is bookkeeping with no consumer. Evidence: only two occurrences in the
  file, both writes (`grep -n '_expanded_ids' network.py` → 20, 25); the merge
  path at lines 38-47 never consults it. Repair path: delete the attribute and
  its write, re-run the viz unit tests. **Owner: agent**

### 4. Ops/deploy

- **OI-09** — The deployed revision on the VPS is unknown to this repo — no
  tracked deploy record, tag, or version stamp ties the running stack to a
  commit, and the operator-ruled check has not been run. The exact operator-run
  command (password read from the repo-adjacent access doc, never echoed;
  scoped so co-tenants are untouched):

  ```bash
  # operator-run, from the dev machine; sshpass is MANDATORY (no interactive prompt):
  SSHPASS="$(awk '/limes \(SSH/ {print $NF}' <access-doc>.md)" \
    sshpass -e ssh <limes-user>@<limes-host> \
    'cd /opt/limes && git log --oneline -1 && docker compose ps --format json | head -5 && systemctl is-enabled limes.service'
  ```

  (operator substitutes the real access-doc filename, user and host — the
  agent neither knows nor looks them up). Evidence: this repo has 0 tags
  (`git tag -l | wc -l`), no deploy docs (`git ls-files` has no
  deploy/VPS file), and no tracked deployment record; the deployment claim
  (deployed 2026-09-07 at `/opt/limes`, boot-persistent `limes.service`)
  exists only in operator session context, not in any tracked file.
  Repair path: operator runs the command, pastes the output into this
  ledger's Closed section; agent then records the deployed SHA in the
  snapshot table above. **Owner: operator**

### 5. Parked minors (copied out of the git-ignored work trail)

- **OI-10** — `desktop/src/limes_desktop/views/query_builder.py:211-214`
  refills the relation combo with `refill_relation=False` on text change, so
  selecting a "self-both" relation whose admissible direction set depends on
  the relation (not just the type) can leave a stale selection in the
  direction combo — the wp-08 reviewer flagged it as a defensible seam, not a
  defect, and it was parked rather than ruled on. Evidence: `.superpowers/…/progress.md`
  Task 8 line "self-both relation resets user's selection; suggest
  refill_relation=False"; code at lines 211-214 (`refill_relation=False`) and
  247-262 (`_refresh_hop` refills direction unconditionally).
  Repair path: either add a one-line comment pinning the current semantics as
  intended (cheapest), or implement the suggested `refill_relation` conditional
  — either way, close this row so the park does not dangle. **Owner: agent**
- **OI-11** — `desktop/src/limes_desktop/resources/web/map.html:19` fetches OSM
  tiles at runtime, so offline use shows a blank map — parked at wp-09 as
  "defensible", but NFR-DC-072 ("no network calls beyond the configured API",
  Requirements doc line 165) is arguably contradicted, not just uncovered.
  Evidence: `map.html:19` `L.tileLayer('https://tile.openstreetmap.org/…')`;
  `docs/LIMES_Desktop_Client_Requirements_v1.0.0.md:165` NFR-DC-072 wording.
  Repair path: operator decides — either amend NFR-DC-072 to carve out map
  tiles (one sentence), or vendor a small offline tile set; then close with a
  pointer to the decision. **Owner: operator** (decision), agent (edit).
- **OI-12** — `desktop/tests/contract/test_model_parity.py` pins nested model
  members only for `QueryResponse`/`NeighborResponse`, not the top-level fields
  (parked at wp-02) — so a top-level field added to either API model can ship
  without a desktop mirror. Evidence: `.superpowers/…/progress.md` Task 2 line;
  the parity test's own comment at line 19 ("core models by name for the
  parity message") and `model_fields` use at line 40 show the mechanism exists
  but was not extended to those two models' top-level fields.
  Repair path: add the two model names to the parity list in
  `test_field_parity()` and run `make desktop-test`. **Owner: agent**
- **OI-13** — `desktop/tests/integration/test_full_flow.py:33-34` bootstraps
  the root `tests/` package by absolute `sys.path.insert`, and the Task 12
  review's deferred note about `__import__('sys')` + duplicated path insertion
  was ruled cosmetic — recorded here so the seam is visible outside the
  ignored trail. Evidence: lines 33-34 as cited (`if _TESTS_PKG not in
  __import__("sys").path: sys.path.insert(0, _TESTS_PKG)`).
  Repair path: none required now — replace `__import__("sys")` with the
  already-imported `sys` in the next touch of that file. **Owner: agent**

### 6. Tooling/hygiene

- **OI-14** — The repo has no CI at all: no `.github/` directory, so the docs
  guard `tools/check_docs.py`, the lint gates, and the offline suites run only
  when an agent remembers to. Evidence: `ls .github` → "No such file or
  directory"; `git ls-files | grep -c .` = 359 tracked files with zero
  workflow files. Repair path: operator decision — add a minimal GitHub
  Actions workflow running the AGENTS.md verification loop's offline subset
  (`ruff`, `mypy`, `tests/unit`, `desktop/tests`), or record that single-
  operator no-CI is deliberate. **Owner: operator** (decision), agent (file).
- **OI-15** — `venv/` and `.venv/` both exist on disk and both are ignored, but
  the AGENTS.md verification loop hardcodes `./venv/bin/…` while wp-01 used
  `uv sync` (which creates `.venv/`) — a fresh session following the docs gets
  command-not-found against whichever directory it does not have. Evidence:
  `ls -d venv .venv` → both exist; `.gitignore:48-49` ignores both; AGENTS.md
  "Verification loop" block uses `./venv/bin/ruff check …` throughout;
  `Makefile:94,97` also uses `./venv/bin/`. Repair path: one sentence in
  AGENTS.md/README naming the canonical directory and the command that creates
  it (`uv venv venv` vs `uv sync`), then verify the loop runs unchanged.
  **Owner: agent**
- **OI-16** — `docs/superpowers/plans/2026-09-09-desktop-client.md` is a
  committed planning artifact inside `docs/` — a work-trail document living in
  the tracked docs tree, distinct from the tracked work trail the repo keeps
  nowhere else. Evidence: `git ls-files | grep superpowers` → this one file;
  the rest of the SDD trail (`.superpowers/sdd/…`) is git-ignored.
  Repair path: operator decision — keep (it is referenced as plan context in
  the progress ledger) or move it to `.superpowers/` with the rest of the
  trail; either is fine, the inconsistency is the item. **Owner: operator**

### 7. Missing guards

- **OI-17** — Nothing enforces the deployment-doc contract mechanically: the
  repo carries `tools/check_docs.py` (type closure, AC numbering, seam
  coverage), but no check pins the deployment story (README §Operations vs
  compose topology vs the actual deployment), which is exactly the class of
  drift OI-01/OI-04 instantiate — the docs claimed local-only while the stack
  ran on the VPS, and no gate would have caught it. Evidence: `grep -n
  'deploy' tools/check_docs.py` → no deployment-related check (file's own
  header, lines 1-22, lists only type-closure/AC/seam checks); OI-01's
  evidence lines show the drift shipped unnoticed.
  Repair path: after OI-01's amendment lands, add a check_docs rule (or a
  guard test) asserting the deployment paragraph in README matches a single
  canonical deployment statement, and prove it fails on a deliberate drift
  before trusting it. **Owner: agent**
- **OI-18** — The desktop client's no-network guarantee (NFR-DC-072) has no
  mechanical check: `desktop/tests/contract/` pins ontology literals and model
  parity, but nothing greps the vendored/runtime web assets for outbound URLs,
  so OI-11's tile fetch sits undetected. Evidence: `ls
  desktop/tests/contract/` → `test_model_parity.py`,
  `test_no_ontology_literals.py` only; `map.html:19` shows the unguarded
  outbound URL. Repair path: add a contract test asserting the only outbound
  hosts in `resources/web/` are the configured API (extend as needed once
  OI-11 is decided); verify it fails against the current `map.html` before the
  decision, so the guard documents the gap. **Owner: agent**

---

## Closing sequence (ordered)

1. **Operator batch first** — OI-01/OI-04 facts, OI-09 deployed-revision check,
   OI-11 and OI-14/OI-16 decisions. These unblock every agent row below.
2. **Verify rows with real runs** — OI-02 (desktop integration on the healthy
   host), OI-03 (smoke pass against the deployed revision). Evidence into the
   Closed section, never asserted.
3. **Agent fixes in dependency order** — OI-05 triage, then the code minors
   OI-06/OI-07/OI-08/OI-13, then OI-10 and OI-12; each closed with the suite
   that guards its file.
4. **Docs amendment + guard** — the OI-01/OI-04 edit lands after any behaviour
   rows it references, then OI-17's mechanical guard is installed and proven
   to fail on a deliberate drift; OI-18's network guard alongside it.
5. **Release mechanics last** — OI-15 (environment canonicalization) plus any
   tag/deploy steps only on explicit operator instruction, per the standing
   constraints above.

**Definition of done:** every row above is in `Closed` with a re-runnable
evidence line; the OI-17/OI-18 guards are green and proven to fail on
deliberate drift; the operator-gated items (OI-01, OI-09, OI-11, OI-14, OI-16)
are decided in the operator's own words, not merely acknowledged. An empty
ledger proves nothing — this one is not empty, and the guards, not the list,
are what keep it empty afterwards.

## 2026-10-07 — Redesign implementation and verification evidence

D-75 and `docs/TESTING_PHASE.md` define the implemented tranche. This is repo-side
work against HEAD `0aa9d67`; no staging, commits, pushes, production data runs,
deployment or real paid inference occurred. R1, A1/A2's API/desktop access, A5,
B1, selector/pin improvements, C4 and the R3/D2 inventory are implemented. R2's
operational CLI and A3/A4/R4/C1/C2 remain open together; C3 and E1 are still pending.
Live model measurement (B2) remains an operator data run; mocked evaluation exercises
the complete scoring/report/pinning path. CI is configured but no remote CI run is
claimed. The initial full spec regeneration awaits the runtime redesign.

Local evidence (2026-10-07, managed cloud host):

| Re-runnable command | Result |
|---|---|
| `venv/bin/ruff check src tests desktop/src desktop/tests` | Passed |
| `venv/bin/mypy` | Passed, 140 source files |
| `venv/bin/python tools/check_docs.py docs/` | Passed C1–C8; includes visible topology/access/accounting claims |
| `docker compose --env-file config/secrets.env.example config --quiet` | Passed without printing configuration/secrets |
| `venv/bin/python -m pytest tests/unit -q` | 737 passed; then 26 API-auth cases passed after the bearer-scheme case regression expanded the suite |
| `QTWEBENGINE_CHROMIUM_FLAGS='--no-sandbox --disable-gpu' venv/bin/python -m pytest desktop/tests/unit desktop/tests/contract -q` | 138 passed |
| `venv/bin/python -m pytest tests/integration -q` | 163 passed |
| `venv/bin/python -m pytest tests/acceptance -q` | 85 passed |
| `venv/bin/python -m pytest desktop/tests/integration -q` | 2 passed, including the previously unexecuted end-to-end flow |
| `venv/bin/python -m pytest tests/unit/test_runtime_docs.py -q` | 3 passed; deliberately changing publication or visible authentication prose is rejected |
| `git diff --check` | Passed |

Local sockets, the Docker daemon and Qt process creation required the managed
sandbox's reviewed execution access. No test invariant was skipped or weakened to
bypass that environment constraint. Container/volume cleanup used fixture-owned
resources only. Existing Starlette/runpy deprecation warnings remain non-failures.
A production Compose smoke/build/deployment was not run: it would start operational
services and fetch source data. Rendered Compose and all test suites are verified;
production startup still requires administrator deployment validation.

### Closed with evidence

- **OI-02** — Desktop integration is now executed: `venv/bin/python -m pytest
  desktop/tests/integration -q` → 2 passed. No paid calls.
- **OI-04** — README and override no longer describe server promotion as override
  removal. Current loopback API and HTTPS/tunnel access are documented. Evidence:
  `venv/bin/python tools/check_docs.py docs/` plus
  `venv/bin/python -m pytest tests/unit/test_runtime_docs.py -q` → 3 passed.
  OI-01/OI-09's original production-deployment evidence remains open.
- **OI-06 / OI-07 / OI-08** — Guard constant renamed, dead timeout removed and unused
  graph-expansion bookkeeping removed. Evidence: desktop unit/contract command
  above → 138 passed, including visualization tests.
- **OI-12** — `QueryResponse`/`NeighborResponse` top-level fields now have parity
  guards against `QueryOutcome`/`GraphNeighbors`. Evidence: desktop contract suite.
- **OI-13** — Dynamic `__import__('sys')` replaced by the existing `sys` import.
  Evidence: desktop integration → 2 passed.
- **OI-14** — GitHub Actions verification workflow added, with offline and graph
  jobs and JUnit artifacts. Its commands are evidenced locally above; remote CI
  execution is pending publication and is not a closure claim about a CI run.
- **OI-15** — Canonical environment is documented as `venv/` created by
  `UV_PROJECT_ENVIRONMENT=venv uv sync --frozen --all-packages`. Make lint/test
  commands use that path and the verification commands above execute successfully.
- **OI-17** — C8 checks the canonical runtime JSON against both Compose files and
  current README/contract snapshots and visible fact tables. Deliberate port and
  authentication-summary drift tests fail the checker as intended.

OI-05/E4 cannot be fully closed: the original ignored
`.superpowers/sdd/2026-09-09-desktop-client/progress.md` is absent in this checkout
(`test -f ...` → absent). Tracked OI-10..18 findings remain available, but the
missing 18-finding source is not reconstructed or declared complete. OI-03's
original deployed smoke behavior, OI-09 deployment stamp, map-network and remaining
semantic desktop items stay open. The old closing sequence is historical; current
remaining work is governed by the testing-phase contract rather than initial gates.

## 2026-10-07 — Repository runtime redesign verification

Implemented the remaining repo-side redesign: three unprivileged services,
operator-only durable HTTP jobs, remote CLI/desktop backup, private Neo4j
lifecycle supervision, mutable model-pin refresh, immutable-image deployment
records, and generated current architecture/operations/testing documents. No
Docker socket or Docker CLI is available to application services. Private backup
HTTP explicitly bypasses egress proxies; job failure diagnostics expose only
exception type or status, never credentials or response bodies.

Live `main` was explicitly pulled before implementation; the baseline checker
also passed after implementation at `e440b74a9e49`. Nothing was committed,
published or deployed. Existing operator configuration and production data were
not changed. Tests use disposable databases/volumes and mocked paid transports.

| Re-runnable command | Result |
|---|---|
| `venv/bin/ruff check src tests desktop/src desktop/tests` | Passed; new deployment/context/config/docs/supervisor tools also checked |
| `venv/bin/mypy` | Passed, 147 source files |
| `venv/bin/python tools/check_docs.py docs/` | Passed C1–C8, including generated-doc and privilege drift guards |
| `venv/bin/python -m pytest tests/unit -q` | 779 passed; subsequent private-HTTP/docs guard verification recorded separately |
| `QT_QPA_PLATFORM=offscreen QTWEBENGINE_CHROMIUM_FLAGS='--no-sandbox --disable-gpu' venv/bin/python -m pytest desktop/tests/unit desktop/tests/contract -q` | 132 passed |
| `venv/bin/python -m pytest tests/integration -q` | 163 existing integration cases passed; new runtime test verification recorded below |
| `venv/bin/python -m pytest tests/acceptance -q` | 85 passed |
| `QT_QPA_PLATFORM=offscreen QTWEBENGINE_CHROMIUM_FLAGS='--no-sandbox --disable-gpu' venv/bin/python -m pytest desktop/tests/integration -q` | 2 passed |
| `venv/bin/python -m pytest tests/integration/test_cli_backup.py -q` | 1 passed, real clean physical dump and recovered database |
| `venv/bin/python -m pytest tests/unit/test_cli_commands.py tests/unit/test_runtime_docs.py -q` | 15 passed after final proxy/diagnostic changes |

The initial new runtime test exposed unreadable packaged ontology artifacts and
private traffic passing through an inherited egress proxy. Those failures were
fixed in the image and private transport; neither guard was weakened. Test cleanup
is scoped to fixture-owned projects. Historical production smoke/stamp claims
(OI-01/OI-03/OI-09) still require an actual administrator deployment; disposable
runtime evidence does not rewrite that history.

E4/OI-05 still lacks the original ignored 18-finding progress log. Its absence
prevents claiming every original finding has been reconciled; tracked OI-10..18
remain available and existing unresolved semantic/map-network items remain open.

`venv/bin/python -m pytest tests/integration/test_runtime_stack.py -q` → **1
passed**. This builds all three images from allowlisted source, starts immutable
image IDs in a disposable project, verifies UID 7474, worker-only spaCy models,
bearer boundaries, command rejection, idempotent backup submission, available
job/version observation during downtime, one nonempty dump, and recovered health.
No production credentials, source ingestion or paid provider requests are used.

Final whole integration command (with headless Qt flags above) → **164 passed**,
including the new runtime case. A preceding repeated build run hit a database
write failure under accumulated managed-Docker VFS storage pressure; removing
only task-created build cache/untagged images restored 23 GB free and the complete
rerun passed without relaxing guards. JUnit evidence is retained in `work/`.
`git diff --check`, generated-doc checks, lint and type checking pass.

## 2026-10-27 — News review investigation: open ingestion defects

WP-NEWS-DESIGN (D-78) investigated the supplied ChatGPT review against `5295cab`.
Full evidence, pinned public source/hash and reproduction instructions are in
[NEWS_REVIEW](docs/NEWS_REVIEW.md). These are new **open** rows; investigation
does not close them. Owner: agent for WP-NEWS-INGEST implementation and evidence.
Existing historical closures and unresolved operator/desktop rows remain intact.

| ID | Confirmed behavior | Repair and closure condition |
|---|---|---|
| OI-19 | GDELT URL has wrong directory/suffix and extra seconds; parser expects plain comma CSV and 55 fields versus published ZIP/TSV with 61 | Complete upstream transport/field-map repair, bounded ZIP parsing and independent format fixture; prove source-to-loader behavior |
| OI-20 | GDELT returns document-kind output with structured assertions; real routing bypasses the structured handler (5 fixture assertions, 0 structured calls) | Explicit mixed-channel handling with gate/cache/retry/reextract ownership and disposable graph evidence for both channels |
| OI-21 | Export-wide synthetic summaries replace per-report evidence; SOURCEURL/DATEADDED are not retained in normalized provenance; event date is labeled publication time | Preserve export/row/report identity, honest dates and separate dispatch versions; prove evidence retrieval without fabricated article text |
| OI-22 | Geography assumes FIPS codes are ISO2, excludes non-US Geo_Type 4/5; slot rounding includes a boundary earlier than fractional `since`; docstrings claim ignored budgets bound work | Correct code mappings, supported geography and inclusive boundary rounding with independent expectations; remove misleading cost-limit claims |

Public inspection downloaded one 76,729-byte export only, without graph writes,
production ingestion, inference or agency access. All 1,178 rows had 61 fields;
the current normalizer rejected the ZIP with `SourceParseError`. The routing probe
mocked handlers, not the routing decision. Existing unit suites describe current
behavior, not upstream compatibility. [ROADMAP](docs/ROADMAP.md) defines complete
repair acceptance and the source/corpus prerequisites for integrated extraction.

## 2026-10-27 — BE-41 documentation reconciliation evidence and new dispositions

OI-16 is closed as a documentation organization decision explicitly authorized by
the user's request to repair the complete repo documentation. The historical
source is preserved in docs/archive/desktop-plan-2026-09-09.md; the original
superpowers path is a compatibility pointer. Current status/sequence belongs to
DESKTOP_ROADMAP.md. Verification: file-preservation comparison against base main,
relative-link checks and the C9 documentation organization guard.

OI-23 is **open**. .github/workflows/ci.yml has offline and graph lanes on separate
runners and triggers both push and pull_request. Full suite commands therefore run
for routine main pushes too. No aggregate candidate gate is defined in that file;
GitHub branch protection/required-check configuration was not inspected. This is
not a claim that remote checks are absent or green. BE-45 must reconcile it with
the delivery contract before its next implementation candidate is accepted.

OI-24 is **open**. Test presence, Compose limits and historical pass counts do not
satisfy measured resource/latency/platform or live deployment/model requirements.
The desktop acceptance matrix and VERIFICATION.md list the exact unclaimed areas.
No code repair, map-policy decision, production operation or paid call occurred.

## 2026-10-28 — BE-42 Closed with direct evidence (OI-19..OI-22)

These are local implementation/acceptance closures on codex/be-42-ingestion-repair,
base live main b093599d3667. The user subsequently requested PR publication; historical rows
remain intact. VERIFICATION records candidate identity, full suites and limits.

- **OI-19 closed:** `tests/unit/test_gdelt_upstream.py` checks a literal official
  URL and unchanged upstream 61-field rows plus corrupt/unsafe/multiple-member,
  compressed/expanded/row limits and schema drift. `test_gdelt_pipeline.py` proves
  production fetch→archive→normalize→loader→authenticated API with a disposable graph.
- **OI-20 closed:** `test_pipeline_run_unstructured.py::test_mixed_channels_survive_document_gate_empty_and_cache`
  proves both deterministic and extracted evidence survive independently, including
  identical relation semantics. `test_mixed_failure_retry_and_reextract_ownership`
  injects initial/replacement load failures, proves replay and no premature cache,
  checkpoint or retraction, then proves empty reextract retracts extracted only.
  Interval closure respects channel; legacy extracted ownership uses extractor_model.
- **OI-21 closed:** independent upstream field positions 0/1/59/60 and row ordinal
  check event/SQLDATE/DATEADDED/SOURCEURL. The graph/API test retrieves exact archived
  bytes by hash and row/member locator and checks missing-text metadata. A separate
  report test proves distinct reports do not collapse. GDELT emits no document;
  no synthetic summaries or assumed article publication time remain.
- **OI-22 closed:** independent country expectations GM→DE, UK→GB, CH→CN, SZ→CH;
  all coordinate geography types, invalid coordinates and exact/second/microsecond
  slot boundaries are checked. A literal endpoint test and bounded-window failure
  prove slot requests/limits. Budget flags remain ignored; no budget-limit claim.

Re-run `venv/bin/python -m pytest tests/unit/test_gdelt_adapter.py tests/unit/test_gdelt_upstream.py tests/unit/test_pipeline_run.py -q`
and `venv/bin/python -m pytest tests/integration/test_gdelt_pipeline.py tests/integration/test_pipeline_run_unstructured.py -q`
with disposable Docker access. Full inventory/results are in VERIFICATION.

The first full integration run exposed an invalid GISCO fixture that previously
advanced last_success_at despite a parse error. It now uses the existing valid
GISCO fixture, preserving the stricter no-error checkpoint rule. Docker buildx
metadata initially hit read-only ~/.docker; setting BUILDX_CONFIG to ignored
workspace work/be42/buildx fixed the environment without changing credentials.
The four affected checks and the final full graph suite passed. No guard was skipped.

Mentions, article acquisition, paid agency quality, representative resource
measurement, hosted required statuses and production deployment remain unclaimed
under BE-43/45; unrelated OI-01/03/05/09/10/11/18/23/24 stay open.


## 2026-10-28 — BE-43/DC-15 local implementation acceptance

D-82 records the user's confirmed investigation tracking contract and supersedes
the pre-existing corpus/procurement coding gate. LIMES now sets up DE/EN search
feeds from tracked graph entities/relations, refreshes identity/aliases each cycle,
and acquires them automatically inside the existing worker. Track edits and
pause/resume persist; failed/interrupted cycles require manual replay. Unchanged
reports remain cacheable despite unrelated feed changes. Original RSS, entry
bytes and acquisition manifests are archived; publication/update/unknown times,
source versions, dependent dispatches and missing full text are distinct.

The shared extraction/resolution/loader path stores qualified NewsClaim artifacts,
never positive fact edges for denials/proposals. Disposable graph/API evidence
covers preserved contradictions, exact spans, unknown event time, idempotent
retry, failed replacement preservation and successful archive-only retraction
scoped to one document. Desktop controls expose entity/relation tracking, claim
qualifications, prior versions and explicit evidence gaps; an asynchronous reply
cannot substitute evidence from another claim. Ontology 1.1.0 is additive; legacy
schema/cache behavior and queued request UUID identity remain compatible.

Final commands and candidate manifest are in docs/VERIFICATION.md. Backend unit,
desktop unit/contract, complete graph integration, acceptance and desktop integration
suites pass. Tests mock news/model transports and use disposable graph volumes.
The single successful public RSS format inspection is source qualification only,
not production ingestion or paid quality evidence. Existing OI-01/03/05/09/10/11/18/24
obligations are not closed. OI-23's repository triggers/gate are repaired, but
hosted execution and required-status configuration remain unverified.

No staging, commit, push, PR, deployment or production/model run occurred. Missing
full article text and undisclosed original-agency correction/syndication metadata
remain source-coverage limits, not inferred facts or new user-supplied prerequisites.

Publication update (2026-10-29): after the local acceptance above, the user
explicitly requested preparing and opening the BE-43/DC-15 PR, authorizing its
commit and push. Deployment and production/model runs remain outside that request.


## 2026-10-29 — BE-44/DC-16 candidate boundaries

Cross-source implementation and final candidate verification are recorded in
ROADMAP/VERIFICATION. Event candidates and operator reviews never close unknown
source coverage, article availability, entity/event identity or independent
corroboration by inference. The new coordinate-only investigation map requests no
tiles; existing map policy/network-guard obligations OI-11/18 remain in DC-14.
Current startup/manual/reference-platform and representative resource/recovery/
paid-quality/deployment obligations remain OI-01/03/05/09/23/24, DC-14 and BE-45.
No production acquisition, paid evaluation, deployment or historical issue closure
is inferred from the disposable cross-source scenario.

## 2026-10-29 — BE-45 waiver and hosted evidence disposition

The user selected BE-45 and explicitly waived the requirement for operator
evidence and separately authorized production/paid runs (D-84). OI-01/03/09
therefore cease to block this package, but their production facts remain unknown.
These are waived acceptance gates, not evidence-based defect closures. No
production endpoint or paid model was invoked to fabricate that evidence.

OI-23 hosted execution is now directly checked: PR #11 head
`a0232cd8dcf5055178d37e513a0ec9e8df4ea1db` passed offline, graph and candidate-check
in [run 40824901246](https://github.com/playa77/limes/actions/runs/40824901246).
Main `44ab4eb605a26ac87fcf8f77eb60848030fb5fc3` passed bounded smoke and
candidate-check in [run 40827109504](https://github.com/playa77/limes/actions/runs/40827109504).
Rerun evidence reads: `gh api repos/playa77/limes/actions/runs/RUN_ID/jobs`.
`gh api repos/playa77/limes/branches/main/protection/required_status_checks`
returned HTTP 403 (Resource not accessible by integration). Required-check
configuration is unverified and remains a waived operator-evidence obligation.
These hosted results certify their exact revisions, not this unpublished candidate.

OI-05's absent original review trail remains absent. Current source, tests and
this explicit evidence disposition cannot reconstruct it. DC-13/DC-14 historical
review, map correctness and platform/manual obligations are preserved. OI-24's
production/model/platform evidence remains unmeasured under D-84; candidate
recovery and bounded resource observations are recorded separately in VERIFICATION.

Final BE-45 candidate report passed all five suites and shared guards. Direct
recovery evidence: `venv/bin/python -m pytest tests/integration/test_cli_backup.py
-q --junitxml=work/recovery.xml` restores known marker and payload contents from
an offline-loaded dump, recording dump size, load/start/verify duration and bounded
memory/storage observations as suite properties. VERIFICATION retains exact final
source fingerprint and numerical results. This is evidence for that failure mode,
not closure of production-scale or paid-model quality evidence by proxy.


## 2026-10-29 — BE-46 enrichment evidence boundaries

The complete implementation candidate is tracked in ROADMAP/BACKEND_ROADMAP and
VERIFICATION. Both adapters archive source evidence and expose section/identity/
date/completeness gaps; no missing row is interpreted as disposal, resignation or
zero ownership. Original DE/EN revisions and bounded Yahoo issuer/listing payloads
are source-format qualification only. Reviewer-supplied mappings, secondary source
trust and unknown full-board/holder/report coverage remain explicit. No production
ingestion, paid quality, commercial/retention certification, deployment or new
historical issue closure is inferred. Existing OI-05/10/11/18 and DC-14 obligations
are unchanged; the BE-45 D-84 waiver is not relabeled measured evidence.


BE-46 final acceptance update: work/be46/final-5/report.json passes with all five
suites, exact source identity and zero failures/errors/skips. VERIFICATION maps
all nine backend acceptance items to direct source/graph/API/desktop evidence.
Earlier failed/interrupted candidates are retained, not counted as acceptance.
No existing issue is closed by assertion or cumulative pass counts.


## 2026-10-29 — DC-14 correctness closures and external evidence disposition

D-86 preserves the API-only contract with a conforming coordinate-only map.
Live-fetched base `a434adc0fe4b`, branch `codex/dc-14-desktop-qualification`.
Candidate source manifest is retained in `work/dc14/final-2/source.json`;
VERIFICATION records the passing full candidate and failed prior run.

- **OI-10 closed locally:** `test_builder_self_both_and_entire_suffix_refill` and
  existing schema-driven builder tests prove retained admissible direction/target
  choices, invalidation through all later hops and exact submitted-chain admission.
  This is a behavior repair with D-86 policy, not closure by documentation alone.
- **OI-11 closed locally:** `map.html` no longer registers a tile provider. Its
  visible coordinate-only notice, bounded finite LatLng geometry and selected
  relation are checked by actual Leaflet rendering. No requirement exception or
  tile-service access is inferred. Reference desktop evidence remains separate.
- **OI-18 closed locally:** every WebEngine profile installs LocalResourcesOnly
  before its first local page load. The policy denies HTTP(S)/WebSocket/data and
  arbitrary local files; allowed resources stay in the resolved bundle directory
  or the exact Qt WebChannel URL. `test_actual_web_pages_selection_render_and_forbidden_request`
  renders all three shipped HTML pages and proves each real interceptor rejects
  an attempted external image, even with Qt's independent remote-access setting
  relaxed. The API client separately forbids cross-origin redirects before sending
  the next request; existing same-origin redirect compatibility remains covered.

Re-run: `QT_QPA_PLATFORM=offscreen QTWEBENGINE_CHROMIUM_FLAGS='--no-sandbox --disable-gpu'
venv/bin/python -m pytest desktop/tests/unit desktop/tests/contract -q`.
The final candidate's desktop lane passes **147** cumulative cases with zero
failures/errors/skips. The new startup JUnit observation is 0.8070263199997498 seconds
from cold shell imports to typed search on Debian 13/offscreen, with WebEngine
core/widgets absent. This is not the Ubuntu reference-machine ≤3s certification.

[DESKTOP_QUALIFICATION](docs/DESKTOP_QUALIFICATION.md) is an explicit current
re-review and maps every grouped FR, NFR and AC to bounded evidence or a named
external obligation. **HIST-DC-1/OI-05 remains open:** the original ignored review
log is absent, and its unknown 18 findings are not reconstructed or waived.
**REF-DC-1** is unavailable Ubuntu X11/Wayland reference hardware/session and human
cross-view qualification. **DEP-DC-1** is an unspecified current administrator
Compose deployment for manual workflow/backup observation. BE-45's waiver does not
supply these facts. No production data, paid model, deployment or historical
review closure is inferred from candidate fixtures.

## 2026-10-29 — OI-25 first full-ingest evidence

The user supplied ERROR_RECORD.md and a public expiring DIP key. Candidate fixes
and fresh bounded public probes are separated from unverified operator facts in
[INGEST_RUN_DIAGNOSIS](docs/INGEST_RUN_DIAGNOSIS.md). No raw job JSON, archived
EUR-Lex response or failed-law exception was supplied. OI-25 remains open; zero
errors or successful production completion is not inferred from mocked tests.

## 2026-10-29 — OI-25 Closed with complete BE-47 candidate evidence

The user's explicit continuation completed the full BE-47 parent on the same
branch. `work/be47/candidate-3/report.json` is passed, with source digest
9381ee7d65ba80c6b7423cb20ab978d1dd4416a99c2ae025730030f18f9564a6,
1,289 cumulative tests, zero failures/errors/skips and no source drift. Run
`venv/bin/python tools/qualify.py --output work/be47/recheck` using a fresh output
directory to repeat the complete candidate. No paid provider or production graph
was used. The 24 new regression cases address distinct behaviors, not a test quota.

`test_current_sources.py` verifies actual GLEIF accounting consolidation,
OffeneRegister historical observation dates, complete daily Transparency XML,
current UBL lot/winner joins and negative awards, search completeness, ISO country
identity compatibility, bulk byte/row bounds, law-index handling, real EUR-Lex
predicates/standalone acts/pagination and aggregate source failures.
`test_ingest47_sources.py` exercises actual fetch/archive/normalize/load/API paths,
unchanged original compressed bytes, manifest provenance, idempotent replay and
initial-failure/success/failure/resume catch-up on disposable Neo4j. Existing
DIP/extraction/transport and fetch-parse closure regressions complete the checklist.

Current source migrations are implemented rather than left as placeholders.
OI-26 separates the measured availability limits: the public FSD probe returned
500; the tiny Overpass form probe timed out; two public TED award XML links
returned empty bodies. No full source acquisition or paid model quality is inferred
from fixtures. Unknown original job-log details remain unknown, with reproducible
law-index/CDM defects independently repaired. No staging, commit, push, PR,
deployment or production full-ingest run occurred.


## 2026-10-31 — OI-27 BE-48 implementation and qualification blocker

[Repair acceptance mapping](docs/INGEST_RERUN_REPAIR.md) records the complete
implementation and supplied evidence disposition. VERIFICATION preserves three
failed full candidates, passing affected/unit/graph/acceptance/desktop checks and
the successful isolated backup recheck. The mandatory isolated runtime-stack
check still fails with explicit `No space left on device` extracting the worker
language-model wheel. OI-27 remains open for full qualification on an adequately
sized executor; no deployed success or paid-model quality is claimed.


## 2026-10-31 — OI-28 third-ingest repair selected

Operator reports confirm BE-48 deployment and Transparency Register's 173,562
assertions with an advanced checkpoint. Feeds abort on a repository Wikidata action
typo; a small Overpass probe succeeds while the original full query times out.
OSM workload repair belongs to BE-49, rather than evidence that its service is
universally unavailable. TED HTTP 429 and FSD HTTP 500 remain OI-26 observations;
the later FSD probe result is absent. GDELT's bounded structured result and corrected
law-node counts are supplied operator evidence, not new local data runs.


BE-49 final verification: the frozen candidate source digest is
`a4608e6d217319d55968fa15b21d99450f7b92a0988f585c8fe022ccfc0cf4a0`.
All source/graph/acceptance/desktop checks pass (1,315 cases); the required runtime
lane fails during Compose startup. Repeating the exact fixture command yields
`Error response from daemon: no space left on device` with Docker `vfs` on the
7.9 GB executor. No parent closure or passing deployment is inferred. VERIFICATION
retains failed/interrupted attempts, affected evidence, exact timings and cleanup.


## 2026-10-31 — OI-28 adaptive acquisition follow-up (BE-50)

Fixed-grid capacity failures now have a bounded subdivision implementation.
The frozen BE-50 candidate passes 1,321 cases; the runtime-stack lane fails with
reproduced executor disk exhaustion during container creation.
[Acceptance](docs/OSM_ADAPTIVE_ACQUISITION.md) distinguishes source/graph verification
from unresolved deployment, live nationwide capacity and runtime qualification.
Existing OI-28 obligations remain open; no production-success claim is made.


## 2026-11-04 — OI-30 fifth ingest-source repair

Supplied operational report and handoff at
`~/limes-ops-reports/2026-11-04/02-deployed-and-validated-be-50-be-51/`
record healthy deployment of revision `4ef67c8` and a successful dedicated embedding
probe. Feeds yielded 70 records, wrote 115 assertions, rejected 14 assertions and
recorded 15 errors, then failed on one HTTP 410. This is not successful feeds
acceptance. TED 429 without Retry-After and FSD 500 were retained prior observations,
not re-probed by that deployment session. OSM transport timeout/capacity remains
OI-28 and outside BE-52. [BE-52 contract](docs/INGEST_SOURCE_REPAIR.md) preserves
those boundaries and the exact checkpoint/rejection replay semantics.


BE-52 acceptance evidence: final candidate 3 in VERIFICATION passes all 1,337 cases,
including current three-service runtime/physical recovery. Source manifest matches
the reviewed branch; earlier failed attempts remain retained. This supplies current
runtime evidence for the descendant containing BE-48 through BE-51, without
rewriting their frozen failed reports or claiming source/corpus recovery. OI-30's
implementation defects are locally accepted; the operator still owns explicit
version-pin upgrade, feed URL disposition and separately permitted deployed quality
measurement. TED/FSD remain OI-26; OSM timeout/capacity remains OI-28.

## 2026-11-04 — OI-31 BE-53 local closure and retained external obligations

Owner chooses removal of EUobserver and the full OSM transport package. All scoped
implementation/checklist items pass in the frozen BE-53 candidate, including the
three-service runtime lane on this larger executor; see VERIFICATION. Existing
BE-49/BE-50 cursor/lock and checkpoint obligations remain intact, no schema migration.
No production feeds/OSM run was requested or performed. Feed extraction rejections,
TED/FSD availability, GDELT backlog and nationwide acquisition capacity remain open.
The supplied operator report records BE-51's successful embedding probe and healthy
BE-50/51 deployment; it does not establish full source acquisition or retroactively
qualify their failed frozen candidates. PR #21 owns its independent feed-failure
handling and extraction changes. PR #21 merged during final verification; the
shared retry-block overlap is reconciled, and the current integrated candidate
passes all 1,348 cases. No source availability/production success is inferred.

## 2026-11-04 — OI-33 BE-55 selected owner decisions

The supplied deployed report observes a GDELT fresh-day job advancing the checkpoint
past the historical gap and OSM aborting after a child retry exhaustion. BE-55
addresses oldest-prefix backfill when the checkpoint is still older, and durable
per-leaf acquisition failure with sibling continuation and fail-closed loading.
Local acceptance is mapped in [recovery contract](docs/GDELT_BACKLOG_OSM_LEAVES.md).
Existing deployed checkpoints do not prove coverage of skipped history. Operator
re-runs, a separately reviewed lost-anchor repair and live capacity remain explicit.

OI-33 local implementation closure evidence: the authoritative BE-55 frozen
candidate passes all shared guards and 1,355 cases with unchanged source manifest
(VERIFICATION). The actual CLI/disposable-graph regression proves consecutive
96-new-slot windows, missing-slot/malformed-row checkpoint blocking and lock
release. OSM regressions prove four rotated child attempts, durable failure before
sibling I/O, complete-before-load, legacy-cursor resume, cap/pending survival and
recovery. Seven new distinct cases; cumulative passes are not coverage count.
Operator acquisition/corpus coverage remains open. No automatic historical
checkpoint rewind is introduced; the supplied already-skipped gap is not closed.

## 2026-11-04 — OI-32 feeds evidence geometry, iteration two

Supplied deployed `029f2fce` report: prompt/schema 1.1.0 feeds wrote 96 assertions
with six rejections; recovery wrote 13 with one record error. The observed
`EVIDENCE_SPAN_MISMATCH: item 1: span 547:631 outside passage 0` stays an error.
BE-54 owns the generation geometry repair and offline qualification;
operator owns effective pin/redeployment and live conformance measurement.
[Acceptance and evidence boundaries](docs/EXTRACTION_SPAN_GEOMETRY.md).

BE-54 local acceptance: full frozen `work/be54/candidate-final/report.json` passes
all 1,350 cumulative cases, with two new distinct regressions and no failures/errors/
skips. Shared guards and source stability pass. OI-32 remains open solely for
operator-effective 1.2.0 deployment and a measured feeds run; deterministic
rejection/archive remain required even after that measurement. See VERIFICATION.

## 2026-11-07 — BE-56 implementation evidence and operator boundary

The full 21-scope implementation candidate and local qualification are recorded in
[VERIFICATION](docs/VERIFICATION.md), with exact public source/fixture evidence in
[BE56_SOURCES](docs/BE56_SOURCES.md). This does not close unrelated deployed-ingest,
OSM/GDELT, model-quality or platform-evidence issues in the current disposition index.
The operator owns deployment, pre-migration backup, explicit ontology/DIP repair,
NL prompt configuration and subsequent dated per-scope acquisition/reconciliation.
No production job is run in this implementation session. A missing, failed, stale
or independently unverified scope must remain visible; national loaded coverage
cannot be claimed from the fixture matrix or local tests.

### BE-56 remaining local qualification obligation — 2026-11-07

A7 remains open: the frozen candidate passes static guards and five lanes / 1,397
tests, but the final runtime-stack fixture cannot create its Docker volume because
the executor’s 8 GB filesystem is full. The exact daemon error, failed report and
unchanged source fingerprint are in [VERIFICATION](docs/VERIFICATION.md). Unused
fixture images were removed to restore space; configured application state was
retained. Environment owner must provide sufficient writable storage; implementation
owner then reruns the complete canonical frozen candidate before accepting A7.
No unrelated issue is closed and no full-package acceptance is claimed.
