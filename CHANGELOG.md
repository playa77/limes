## 2026-11-29 — BE-60 NRW officeholders implementation (PR #34)

- Pin the IT.NRW 2026-06-30 officeholder geography: 29 eligible cities, all
  31 Kreise and five Regierungsbezirke, centrally owned by `limes.geo_scope`.
- Add pure OParl, ALLRIS/SessionNet and regional page parsers; keep missing
  persistent identities and unreconciled source counts explicit.
- Add ontology 1.5.0 episode/body support while preserving legacy identities;
  retain source-dated historical service and unknown month/year service days.
- Reconcile membership episodes independently of people counts and support
  historical term/body reads through the existing public-office API.
- Add bounded API body/role/term coverage and acquired choices, plus the existing
  client’s body filters, history suggestions, episode-safe rows and source evidence.
- Qualify actual Bielefeld/Neuss SessionNet variants and regional source excerpts;
  correct LVR name boundaries and retain RVR executive/LWL finance roles.
- Preserve acquired terms after missing graph loads; keep council dates separate
  from group-entry dates and observation identity uncertainty separate from claims.
- Reconcile OParl snapshots by membership episode IDs so one person holding
  multiple offices survives the structured parser/normalizer boundary.
- Implement multi-format acquisition in `Acquisition` supporting OParl 1.0/1.1 traversal,
  SessionNet/ALLRIS, and regional portals with strict HTTPS and host allowlists.
- Catalogue all 75 scopes in `CATALOGUE_BY_CODE` covering the 29 Großstädte, 31 Kreise,
  5 Regierungsbezirke, RVR, LVR, LWL, and Landesregierung.
- Expand authenticated `/public-offices` API endpoint with namespaced scope selection,
  body/term filters, per-body coverage, and choices; update desktop web client with
  suggestions, coverage badges, and episode row keys.

## 2026-11-28 — BE-60 source authorization and design proposal

- Record approval of official OParl/public-page sources and IT.NRW election
  results for BE-60, including all five Regierungsbezirke (D-112).
- Add the proposed implementation design and complete-parent acceptance
  checklist; no expansion adapter, source registration or ontology change yet.

## 2026-11-17 — NRW entity expansion planned (BE-60–BE-62)

- Record three planned parent packages (D-110, `docs/NRW_EXPANSION.md`):
  BE-60 officeholders (municipal government and Landesregierung), BE-61
  ownership and boards with ontology changes, BE-62 civil society. Planning
  only; no code, source or ontology change.
- Assign omitted categories (D-111): Kreise, Regionalverband Ruhr and LVR/LWL
  governing bodies to BE-60; party Landes- and Kreisverbände to BE-62.

## 2026-11-17 — Nordrhein-Westfalen rescope (BE-59)

- Narrow the product from Germany and the EU to Nordrhein-Westfalen (D-107); time
  window, entity types and relation types are unchanged. `limes.geo_scope` owns
  the NRW identifiers; `DATA_SCOPE_VERSION` gains the geographic scope.
- Select NRW at the source: GLEIF via the LEI API region filter with cursor
  paging; TED via Search API NRW result notices in monthly windows with durable
  receipts; OSM via the NRW area within a 3×4 NRW grid; GISCO reduced to the DEA
  subtree with a pinned NRW postcode extract (`tools/build_nrw_postcodes.py`).
- Emit only NRW-addressed entries from the EU sanctions list and the EU
  Transparency Register (single files without a query interface).
- Add `wikidata_nrw`: NRW-headquartered companies and Vereine from one bounded
  SPARQL query.
- Add `recht_nrw`: NRW laws and ordinances through an interface built on
  recht.nrw.de's public sitemap and law pages (no API exists), with Landtag
  adoption and linked amendment/repeal relations.
- Reduce official rosters to Landtag NRW, NRW Bundestag members (roster Land
  facet) and NRW Bundesrat members; keep existing Bundestag office identities.
- Retire EUR-Lex, GDELT, OffeneRegister, Gesetze im Internet, Bundestag DIP and
  18 non-NRW roster scopes with their adapters, fixtures and tests; remove the
  TED package and bulk-download modules. Archived evidence stays readable.
- Curated feeds 2.0.0: land.nrw and WDR Politik in NRW.
- Runtime contract replaces `all_sources_required` with `geographic_scope: DEA`;
  Design Document 2.1.0 and Technical Specification 2.2.0 restate the contracts.
- Record OI-38 (graph-backed lanes not executed without Docker); OI-37 (no NRW
  state-law interface) is opened and closed by `recht_nrw`.

## 2026-11-12 — Source acquisition from 2020 (BE-58)

- Limit historical acquisition windows and TED packages to 2020-01-01 onward,
  preserving all sources and older facts carried by current snapshots.
- Refresh complete current EUR-Lex/DIP catalogues without filtering internal act,
  update or term dates. Preserve OffeneRegister's original historical vintage.
- Version acquisition journals and completeness by source scope; preserve legacy
  evidence and original acquisition dates during news replay.
- Expose the source boundary through API/desktop and reconcile active contracts.

## 2026-11-10 — Corpus ingestion reliability (BE-57)

- Acquire TED through official monthly/daily packages, with retained compressed
  evidence, bounded member parsing and durable completed-package receipts.
- Persist source windows, HTTP artifacts and successful load receipts across
  interruption; stream large GLEIF/OffeneRegister/GISCO artifacts and bound
  Transparency Register normalization chunks.
- Batch deterministic TED loading and parameterized structured graph writes while
  preserving per-notice evidence, duplicate identity and nearest later intervals.
  Give corpus operations a separate seven-day deadline; retain bounded productive
  slices, transport failures and explicit interrupted-job resubmission.
- Remove fixed EUR-Lex/DIP page ceilings, avoid multiplying EUR-Lex relation
  facets, retain DIP terminal records and drain bounded ingestion backlog.
- Separate initial historical corpus coverage from legacy recent-window success;
  count failed publishers, invalid required identities and structured ontology/loader
  rejections as incomplete outcomes.
- Repair current FSD XML handling, actual legacy TED fields and shared-contract
  award joins; retain laws lacking gazette citations with honest source identities.
- Expose live blocked/progress/stale states and selected windows through the API
  and desktop. Record all-source availability/scope limitations and pending full
  ingestion evidence in docs/CORPUS_INGESTION_RELIABILITY.md.

## 2026-11-10 — Current-release qualification repairs (BE-45 / DC-17)

- Repair native browser fetch, search URL synchronization, visualization lifecycle,
  timeline selection and temporal filtering of retained neighbor expansions.
- Prevent Leaflet zoom-transition callbacks from outliving a removed map during
  tab or route changes; automatic data fitting is immediate.
- Publish health recovery even when React Query retains an identical cached payload;
  clear stale authentication prompts after successful health checks.
- Preserve valid empty API free text; repair backup readiness gating, dump reporting,
  cancellation and request retention across view navigation; improve error contrast.
- Permit cold cypher-shell startup within the existing overall supervisor readiness
  deadline; stop further probes on shutdown and preserve clean dump/authentication checks.
- Reclaim only stale owned Neo4j browser extraction directories between database
  processes, preventing backup restarts from filling temporary storage.
- Reduce recovery-fixture filesystem duplication on rootless VFS while retaining
  all dump/restore content assertions and surfacing helper stderr on failure.
- Flatten the self-contained service images using standard multi-stage builds;
  install frozen dependencies/source once and keep the installer outside runtime.
- Apply read deadlines through Neo4j query metadata and preserve Cypher parameters
  named `timeout`; retain read-mode sessions and independent query validation.
- Reproduce DEFECT-PA1-R1 and establish a fresh disposable graph before the composition
  guard test. The production downgrade guard is unchanged.
- Add behavior regressions and requalify the complete current release. Exact results
  and external ingestion/human-testing boundaries are recorded in
  docs/CURRENT_RELEASE_READINESS.md and docs/VERIFICATION.md.

## 2026-11-09 — DC-17 ReUI web desktop (launcher + SPA)

- Replace the PySide6/QWebEngine/pytest-qt desktop with a React 19 + Tailwind
  v4 + ReUI SPA (`desktop/web/`) served by a FastAPI launcher
  (`desktop/src/limes_desktop/`): static SPA serve with deep-link fallback,
  `/api` bearer proxy (loopback-only, verbatim bodies, bounded same-origin
  redirects, cross-origin refusal), XDG profiles (name+URL), flock
  single-instance guard, `--version`.
- Regenerate the contract machinery: committed `openapi.json`/`schema.ts` from
  the live API app plus pytest-only freshness and TS-client-surface parity
  tests; the ontology-literal guard now scans `desktop/web/src` too.
- Port all desktop flows to the SPA (search/entity/NLQ/builder/console/
  history/viz/news/ops/offices/backup with shared coverage and bitemporal
  filtering); vitest pins the pure modules; integration drives the launcher
  against the real API and a disposable graph.
- Update Makefile targets, CI lane structure (new pnpm `web` job, Qt
  libraries retired), `tools/qualify.py` web lane, desktop contract docs
  v1.1.0, DESKTOP_ROADMAP DC-17 row, desktop README and renderer text.
- Retire the retired stack's dependencies from the workspace lock (uv.lock
  regenerated without PySide6/pytest-qt/shiboken).
- Full candidate `work/dc17/candidate-final-6` passes all lanes on the
  publication commit `06cb16f` (1,327 pytest cases + web lane, zero
  failures/errors/skips), including the new `web` qualification lane and
  runtime-stack on this executor. Evidence and change accounting recorded in
  VERIFICATION; earlier failing attempts 1–4 and the superseded `-5` pass are
  retained (the `-6` requalification covers the tracked OpenAPI contract
  file's packaging fix).

## 2026-11-07 — BE-56 German parliamentary members and federal officeholders

- Implement all 21 official current-roster mappings, bounded resumable acquisition,
  original evidence archives and per-scope reconciliation/freshness reporting.
- Add ontology 1.4 scoped identifiers, parliamentary groups and roster artifacts;
  preserve canonical identity and DIP history through additive source-owned repair.
- Expose authenticated public-office reads, audited identity review jobs and generic
  desktop coverage/evidence navigation. Version NL query guidance as 1.1.0.
- Qualify real source fixtures, public DIP authentication and disposable graph/API
  behavior. See VERIFICATION for full candidate results; no production load is claimed.
- Full acceptance remains blocked at A7: the runtime-stack fixture exceeds the
  executor’s 8 GB disk; five test lanes / 1,397 tests and static guards pass.

## 2026-11-07 — BE-56 parliamentary member and federal-officeholder planning

- Set the next person-coverage priority to all serving Bundestag members and
  members of all 16 state parliaments, including the city states, plus all serving
  judges in both Bundesverfassungsgericht Senates, all regular/deputy Bundesrat
  members and the serving Bundespräsident or Bundespräsidentin.
- Add the next-session implementation plan, source-discovery matrix, identity and
  mandate/party/group contracts, DIP migration needs and full acceptance checklist.
  Cover Senate assignment, represented Land/member class and presidential tenure
  with institution-appropriate office intervals and 21 distinct coverage scopes.
- Reconcile design/technical specifications, backend/desktop roadmaps and index.
  Documentation only; no roster acquisition or runtime implementation occurred.

## 2026-11-04 — BE-52 ingest source repair

- Partial feed acquisition survives individual dead feeds; all-feed failure still
  names every failed URL. Empty feeds runs never advance source success.
- Versioned ontology-constrained extraction schemas/prompts 1.1.0 and 2.1.0,
  with explicit evidence offsets; defaults/example use 1.1.0. Historical versions
  and rejection archives remain intact. Ollama honors the requested prompt version.
- Shared HTTP transport logs every response/transport failure, including the final
  attempt; TED/FSD keep bounded backoff and server cooldowns without endpoint changes.

## 2026-11-04 — BE-55

- GDELT rolling backfill addresses an older checkpoint, fetching at most 96 new
  slots per explicit submission; fresh-day and other-source windows are unchanged.
- OSM durably records exhausted leaf failures, continues eligible siblings and
  fails incomplete acquisition before graph loading. Explicit re-runs reuse
  acquired leaves; old cursors default the new failed-leaf map to empty.

## 2026-11-04 — BE-54 extraction span geometry

- Add prompt/schema 1.2.0 with explicit passage-local Unicode lengths and
  per-batch index/offset upper bounds in both extraction transports; defaults and
  public settings example select 1.2.0. Historical contracts remain supported.
- Preserve independent deterministic rejection, raw archives and checkpoint/cache
  failure semantics. Operator must update explicit settings pins and redeploy;
  reduced live rejection rates remain unmeasured.

## 2026-10-31 — BE-48 second full-ingest repair

## 2026-10-31 — BE-50 adaptive OSM acquisition

Overpass cells reporting query timeout or memory exhaustion now subdivide into
four durable child cells. Restart reuses successful leaves; finite depth/request
limits preserve incomplete state without advancing source success. Existing
BE-49 cursors remain compatible. Production nationwide completion is unverified.

## 2026-10-31 — BE-49 third-ingest repair (candidate)

- Fix Wikidata's `wbgetentities` read action and identify API error objects.
- Acquire OSM through 80 bounded, paced geographic queries with archived original
  responses, durable resume state, strict completeness checks and replay after load
  failure. Deduplicate boundary elements deterministically by type and id.
- OSM asset keys now include their element type; unoperated assets are retained.
  Existing ambiguous numeric-only keys are preserved for explicit migration review.


- Match extraction wire schemas to the parser's array contract in both extractors;
  retain bounded rejection diagnostics locally and use provider-neutral call logs.
- Continue later curated feeds before reporting aggregate failure; replace the
  Bundesregierung URL with the verified official press-release RSS endpoint.
- Honor server Retry-After cooldowns without retrying early; fail excessive waits
  explicitly. Repair invalid XML controls/references without relaxing structural,
  date/count or original archive-evidence integrity.
- Explain structured GDELT and standalone-law counters from source/job evidence.

## 2026-10-29 — BE-47 first full-ingest repair

- Wire masked DIP credentials into header auth and handle current fields,
  UTC date filters and cursor pagination. Keep credentials out of archive URLs.
- Use provider-compatible extraction messages, retry remote disconnects and close
  durable runs for fetch/search parsing failures; submit Overpass form data.
- Parse current TED UBL and complete bounded iteration, official Transparency XML,
  historical OffeneRegister bzip2 observations and actual EUR-Lex CDM predicates.
- Add ontology 1.3.0 direct/ultimate financial consolidation without reinterpreting
  ownership. Archive original bulk snapshots before bounded chunks, with manifest
  provenance exposed through graph/API/desktop mirrors.
- Advance default catch-up through covered prefixes with a durable first-window
  anchor; failed windows never skip history. Continue ingest-all source failures
  and fail its aggregate job. Archive laws indexes without a permanent parse error.
- Qualify fixtures and disposable behavior; retain explicit upstream availability
  and unrun production/paid evidence limits.

## 2026-10-29 — DC-14 desktop correctness and qualification

- Preserve admissible builder choices and propagate upstream changes through all
  later hops. Revalidate the complete schema-derived chain before submission.
- Remove external map tiles, enforce bundled WebEngine resources and same-origin
  API redirects, correct Leaflet coordinates and retain explicit missing geometry.
- Register actual JS/Qt slots; redraw original results for shared selection and
  independent validity/belief filters; retain incremental network expansion and
  coverage. Keep ontology and API model guards intact.
- Defer WebEngine loading and perform startup/periodic connection probes off the
  GUI thread, detect recovery and reject old-profile replies. Expose existing views
  through navigation, preserve saved-query capture across pages, and connect backup
  capability/confirmation/output/job identity/post-backup health to the shell.
- Preserve per-execution automatic NL history so repeating a desktop question
  succeeds; manual saved-query duplicate rejection remains intact.
- Add real web-rendering, forbidden-request and actual-widget disposable API/graph
  regressions. Record current re-review and a requirement-level evidence matrix;
  missing original review, Ubuntu reference sessions and real administrator
  deployment remain named evidence obligations, never inferred from mocks.

## 2026-10-29 — BE-46 entity context and company enrichment

- Register selection-only Wikipedia and Yahoo Finance adapters with bounded
  reviewed operator jobs, raw archival evidence, section failures and manual replay.
- Preserve DE/EN revision context and attribution without inference; optional shared
  qualified extraction retains exact revision spans and registry company identity.
- Add ontology 1.2.0 source-section snapshots, typed company/holder/role/calendar/
  report observations and separate security/listing identity. Never sum overlapping
  holders or infer zero holdings, disposal, resignation or complete boards.
- Keep generic ingest/re-extraction selection-safe, turn malformed typed provider
  sections into durable failures, and repair bounded HTTP double decompression.
- Expose acquisition history, source dates, freshness and unresolved identity through
  authenticated API reads and desktop mirrors/evidence views.

## 2026-10-29 — BE-44 / DC-16 cross-source temporal investigation

- Combine tracked news claims, coded observations and source-stamped assertions
  with independent validity/recorded-time filters and bounded coverage diagnostics.
- Suggest unresolved event matches; preserve immutable operator match/assessment/
  independence reviews without rewriting source evidence or merging identities.
- Add paired desktop network, coordinate-only map, timeline and evidence navigation;
  preserve unknown dates, dependent reporting, API failures and request ownership.
- Expose bounded archive previews through authenticated evidence reads. Additive
  graph provisioning preserves the existing ontology/schema/prompt/cache contracts.

## 2026-10-29 — BE-45 candidate qualification

- Add a reproducible full-candidate runner with live baseline, source manifest,
  exact commands/durations/logs/JUnit, fresh evidence directories and fail-closed
  reports for failures, missing results, interruption and source drift.
- Extend disposable backup acceptance to delete live content, restore the physical
  dump offline and verify known marker plus 1,000 synthetic payload nodes; retain
  restoration, dump-size, sampled memory and storage observations in JUnit.
- Record the user's operator-evidence/authorization waiver without claiming
  unmeasured production, paid-model quality or reference-platform acceptance.

## 2026-10-28 — BE-43 / DC-15 dynamic investigation news

- Persist investigations tracking entities/relations; automatically discover and
  acquire bounded DE/EN news search feeds from current graph names and aliases.
  Support pause/resume, durable per-investigation cycle status and manual replay.
- Archive feed bytes, stable dispatch envelopes and acquisition manifests; retain
  source versions, unknown dates, dependent reporting and missing full article text.
- Add schema/prompt 2.0.0 qualified extraction and additive ontology 1.1.0
  NewsDocument/NewsClaim artifacts. Proposals/denials never become factual edges;
  preserve legacy schema/cache meaning and archive-only replacement ownership.
- Add authenticated claim/evidence/filtering/review APIs, an evolving evaluation
  pool and paired desktop investigation controls, qualified evidence and timeline
  semantics. No production acquisition, paid evaluation or deployment is run.
- Separate bounded main smoke from full PR/manual CI lanes with a fail-closed
  candidate-check aggregate; hosted required-check configuration remains unverified.

## 2026-10-28 — Wikipedia and Yahoo Finance enrichment planning (D-80)

- Integrate planned Wikipedia revision-linked entity context and Yahoo Finance
  company governance, shareholder structure and earnings/report metadata into the
  core architecture and technical specification.
- Define BE-46 as one full backend delivery with identity, ontology, loader and API
  migrations, dated holdings and role semantics, provenance and availability checks.
- Preserve German and European policy scope; comprehensive EU-27 coverage remains
  deferred. Both adapters remain unimplemented; no ingestion or deployment occurs.

## 2026-10-28 — BE-42 coded-source ingestion repair

- Decode bounded official GDELT ZIP/61-column TSV exports with correct filenames,
  FIPS country conversion, geographic types 1–5 and inclusive fractional slots.
- Preserve coded export/member/row/event/report/time evidence through graph/API;
  remove fabricated article summaries and expose missing text explicitly.
- Process structured and document channels independently; preserve retry/cache and
  reextract ownership, load replacements before retraction, and keep checkpoints
  within covered windows without advancing on partial record errors.
- Add upstream-derived format and disposable graph/API/channel regressions.
  Mentions/article acquisition and production qualification remain separate work.

## 2026-10-27 — BE-41: repository specification and status reconciliation (D-79)

- Establish separate BE/DC sequences with every historical package, evidence,
  superseded behavior, current gaps and next action. Recover the deleted backend
  roadmap and preserve original desktop tasks as clearly inactive archives.
- Integrate news into core design, module/data/API contracts and desktop surfaces;
  remove the separate target architecture and place new work after actual dependencies.
- Reconcile active authentication, passive accounting, split configuration, non-root
  three-service runtime, HTTP backup and operational job contracts. README describes
  the whole intended product; status/evidence lives in dedicated registers.
- Add documentation authority/navigation, current issue disposition and explicit
  verification limits. OI-16 archival ambiguity is closed; OI-19..22 remain open;
  OI-23/24 track workflow configuration and unmeasured acceptance obligations.
- Documentation/renderer/guard changes only; no runtime code, fixtures, production
  data or paid calls. Exact verification and remaining blockers: docs/VERIFICATION.md.

## 2026-10-27 — WP-NEWS-DESIGN: integrated news design and issue investigation (D-78)

- Evaluate the supplied review; plan agency/news extraction inside LIMES with
  shared archive, resolution, ontology, loader, API and desktop. Omit the
  standalone extractor/utility and independent event-ledger iteration.
- Define source/version/evidence and qualified claim/event requirements, and
  complete ingestion, extraction and analysis packages with acceptance/blockers.
- Confirm GDELT ZIP/TSV/column-map, mixed-record routing and report-granularity
  defects; identify additional geography and slot-rounding issues (OI-19..OI-22).
- Update generated architecture, README, operations/testing guidance and historical
  document navigation. This changes documentation and its renderer only; runtime
  repairs and agency extraction remain planned. Evidence: docs/NEWS_REVIEW.md.

## 2026-10-07 — Complete runtime/access redesign (D-77)

- Replace idle worker and Docker socket/control tools with bounded durable jobs,
  an operator-only API and an HTTP remote CLI; operational Make targets use HTTP.
- Run all services unprivileged with dropped capabilities and read-only config.
- Replace inline database boot wrapper and host backup with an unprivileged Neo4j
  supervisor; clean physical dumps always restore and verify database readiness.
- Desktop backup uses typed API jobs asynchronously, without host shell access.
- Store model pins separately on a named volume and refresh API contexts on change.
- Add clean-source immutable-image deployments, revision labels/endpoint, owner
  ACL configuration initialization, allowlisted image contexts, and generated
  authoritative architecture/operations docs with privilege/drift guards.
- Exercise the real three-service runtime only in disposable tests. Paid inference,
  production deployment and the missing ignored review trail are not claimed.

## 2026-10-07 — Testing-phase redesign foundations

## 2026-10-07 — Pin-write validation and regression checks

- Reject empty/unknown pin roles and invalid stages before modifying model pins.
- Verify failed/partial pin updates preserve the original file, failed ledger
  writes preserve process totals, and environment overrides respect pin precedence.
- Reconcile PR #3 with the already-merged foundations; preserve PR #2 behavior.
- Install Qt runtime libraries in the graph CI job as well as the offline job.
- Add a live-main baseline check and local pre-push guard, with stale-checkout
  rejection and fetch-failure regression tests.

Removed the cost governor while preserving usage/run accounting. Added fail-closed
API bearer authentication, session credentials in the desktop, and loopback API
publication; dropped the shipped Dash service. Separated secrets/tuning/model pins,
added locked atomic pin updates and empty-env fallback, typed chat inference knobs,
catalogue validation and complete measured-run evidence. Simplified model iteration
and inventoried guard changes; added CI and fixed tracked desktop hygiene/parity
items. Worker privileges, remote operational commands and backup replacement remain
open. Verification evidence: OPEN_ISSUES.md.

# CHANGELOG — LIMES

All notable changes to this project are recorded here as work happens. Format:
one entry per work package, latest first. Independent version lines (ontology,
gold set, prompts) are recorded in their own changelogs.

---

## 2026-10-06 — Cloud test and desktop shutdown fixes (D-74)

- Backup integration verifies a nonempty dump inside a named archive volume,
  without depending on host permissions or Docker's `/tmp` namespace.
- The shared Neo4j fixture cleans up its container and anonymous volumes on
  success or startup failure, including when used by desktop integration.
- Desktop integration uses synchronous `TestClient` with automatic API lifespan
  cleanup and wires its mock inference client before the natural-language query.
- Visualization widgets stay lazy until shown, retain the latest hidden result,
  flush it after HTML loading, and keep each private profile alive until its
  page is destroyed. Native shutdown and fixture-cleanup regression tests added.

Validation: lint and mypy clean; backend integration 164, acceptance 86, desktop
unit/contract 135, desktop integration 2, and fixture-cleanup regressions 3 passed.

## 2026-09-10 — Documentation sweep — docs↔code reconciliation (code unchanged, D-73)

Full-repo sweep making the documents describe the repository as it is. No code,
test, configuration, Compose, Makefile, ontology or gold-set file was modified
(`git diff -- src tests desktop/src desktop/tests` is empty; every change is a
markdown file).

- **Technical Specification v2.1.0** — §2 project tree gains the `desktop/` uv
  workspace member and its two module paths the tree had drifted from
  (`graph/embeddings.py`, `api/builder.py`), and the "three modules exist that
  v1.x lacked" sentence now matches the four it lists; §3 dependency table gains
  the desktop-client dependencies (`pyside6`, `pyside6-addons`, `pytest-qt`) and
  the `coverage` dev dependency; §8.13 names the desktop client as the second API
  consumer under the same no-ontology-literals rule; §13.3 bootstrap lists the
  one-shot `make stamp-embeddings` step between steps 6 and 7; the two stale
  promises of a "Document 3 — Implementation Roadmap" are removed. The §4.2
  embedded `.env.example` was diffed against the real file — identical, no edit.
- **Design Document v2.0.0** — companion-documents row names the desktop doc
  pair; §4.13/§6.5 record the desktop client as a second user-facing API
  consumer; §5.2's supertype column label now explains its em-dashes; §5.8 drops
  `UN Digital Library`, a source that exists nowhere in the registry or
  `feeds.yaml`; §6.6 gains `stamp-embeddings`; the drafting footer is removed.
- **README.md** — architecture diagram branches the query API to both consumers;
  operation table gains `make desktop-run`; documentation table lists both
  desktop docs; the "two remaining authoritative artifacts" sentence no longer
  contradicts the desktop doc pair; Requirements notes the client's Python/uv
  need.
- **AGENTS.md** — verification loop gains the desktop client's lint and offline
  test invocations; the mypy scope comment now matches
  `files = ["src/limes", "desktop/src/limes_desktop"]`; the architecture rules
  state the desktop guard test and the client-runtime-must-not-import-`limes`
  rule.
- **Desktop client docs** — `desktop/README.md` rewritten from its stale
  "under construction (wp-01)" stub; the Architecture's repository layout, model
  list and testing strategy now match the shipped tree (including `page.py`,
  `query_history.py`, `coverage_panel.py`, and the absence of an automated
  acceptance suite — AC-DC-1/AC-DC-5 remain manual hand-off steps); "async-safe
  method" corrected to the synchronous `httpx.Client` it is.
- **CHANGELOG.md** — the desktop-client entry's work-package range corrected
  `wp-01..wp-12` → `wp-01..wp-13`, with WP-13's final-review wiring and 3xx
  redirect handling added.
- **Implementation plan** — marked as executed and merged at `5ab2d4e`, with the
  `pyside6-webengine` → `pyside6-addons` substitution recorded; tasks and
  checkboxes left exactly as specified.

Verification for this docs-only change: `git diff` touches markdown only (no file
under `src/`, `tests/`, `desktop/`), and `python3 tools/check_docs.py docs/`
reports PASS (C1–C7) after the last edit. No test suite was run for this entry —
an untouched tree cannot be broken by a documentation change.

Recorded from the environment, not from a verification run: `tests/integration`
and `tests/acceptance` error at fixture setup on this host for a pre-existing
reason (Docker publishes the port but does not relay bolt — a raw TCP connect
succeeds, the bolt handshake never answers), so they are verifiable only in CI.

---

## 2026-09-09 — Desktop client (wp-desktop-client-v1, wp-01..wp-13)

A local PySide6 desktop client (`desktop/`, workspace member `limes-desktop`
0.1.0) over the existing HTTP API — specified by
`docs/LIMES_Desktop_Client_Requirements_v1.0.0.md`, designed by
`docs/LIMES_Desktop_Client_Architecture_v1.0.0.md`.

- **Typed API seam** (`api/client.py`): 17 endpoint methods over one
  `httpx.Client`; connection failures → `ApiUnreachable`, non-2xx →
  `ApiError` with the body preserved. Mirrored models in `api/models.py`,
  parity pinned by a contract test (AC-DC-7) against the API routers.
- **Query surfaces**: search with debounce; entity view with VALIDITY vs
  BELIEF label separation (AC-DC-2); NLQ, builder, and Cypher consoles
  all showing the editable Cypher and the coverage panel (which is the
  empty state — AC-DC-3, the hop-level diagnosis instead of a bare empty
  result). No ontology literals anywhere in the client; a guard test
  enforces it (AC-DC-4). No DB access.
- **Saved-query library and ops views**: sources, ingest status, cost
  ledger, ontology versions — read-only; the client adds no write surface
  beyond the API's enumerated ones.
- **Backup dialog** (`backup_runner.py`): streams `limes backup` output
  in the worker container and verifies the dump file plus `/health` after
  restart (AC-DC-5's automatable core).
- **Single-instance guard** (`app.py`): `QLocalServer` named socket, a
  second instance exits quietly (NFR-DC-070). Headless-safe
  (`QT_QPA_PLATFORM=offscreen` before any Qt import; `--version` works
  without a display).
- **Integration flow test** (`desktop/tests/integration/test_full_flow.py`):
  the full path — search → entity → neighbors → query_nl (OpenRouter
  stubbed, no paid calls) → query_builder → query_cypher → save/delete —
  runs the real FastAPI app in-process inside the `ApiClient`'s transport,
  against the shared disposable Neo4j container (AC-DC-1's automatable
  core).
- **Makefile**: `desktop-install`, `desktop-run` (headless sanity by
  default, `MODE=ui` for the GUI), `desktop-lint`, `desktop-test`.
- **Final-review wiring** (`views/main_window.py`): the shared coverage panel
  is docked in the main window — one instance across every query surface
  (FR-DC-034/AC-DC-3); the ontology is fetched at connect and profile change
  so the entity view's neighbors relation filter is populated (FR-DC-022); a
  selection (search hit or neighbor click) fetches the entity and navigates to
  the entity page (FR-DC-010/022).
- **Redirect handling** (`api/client.py`): the `httpx.Client` follows
  redirects, so a 3xx is followed to its final response instead of surfacing
  as an unparseable non-JSON body.

---

## 2026-08-26 — Review follow-up — review-followup-v1.0.0 (operator-approved)

Four findings from the refactor-v1.1.0 code review, implemented and verified:

- **D-68 — the §4.3 downgrade guard now evaluates under the provisioning
  lock.** `_check_ontology_version` moves inside the held-lock region of
  `provision()` (`graph/schema.py` v1.0.3): it reads ontology versions
  stamped on `:Entity` nodes, so checking before acquisition left a window
  where two provisioners with different artifacts could both pass. Release
  stays in `finally`, so a guard rejection cannot leak the lock.
- **D-69 — `strip_model_fence`'s tag made an explicit boundary**
  (`extraction/base.py` v1.0.1): parameter typed
  `Literal["json", "cypher"]` and `re.escape`d before regex interpolation.
- **D-70 — provisioning idempotency asserted exactly-once per index name**
  (`test_schema_provision.py` v1.0.1): replaces the weak Entity-label
  `>= 1` count with the concurrent test's name-based check; one shared
  `_expected_index_names()` helper, `_index_count` removed.
- **D-71 — `components.builder._current_type` promoted to public
  `current_type`** (components v1.0.1, callbacks/builder v1.0.1); loop-local
  renamed to `hop_type` to avoid function-wide shadowing; consumers updated.
- AGENTS.md's verification loop corrected: integration and acceptance are
  separate pytest invocations (whole-tree collection trips over the
  acceptance conftest's `pytest_plugins`, D-63) — the previously documented
  single combined command fails deterministically.

Verified on this tree: `ruff check` + `ruff format --check` clean; mypy
strict clean (109 files); unit 697 passed, integration 164 passed,
acceptance 86 passed against live Neo4j — including
`test_downgrade_guard_rejects_older_ontology` (guard raises under the lock,
release on raise) and `test_concurrent_provision_is_serialized`.

---

## 2026-08-23 — Refactor — architecture consolidation (operator-instructed)

- **S6 — Builder callbacks split out of the query module
  (metric M3).** `ui/callbacks/builder.py` (new; `ui/callbacks/*.py` is a
  wildcarded path in Doc 2 §2) carries `builder_start_type`,
  `builder_hop_change`, `_triggered_hop_control`, `builder_add_hop`, and
  their three Dash registrations, following the module's D-08 pure-
  functions-plus-thin-register pattern; `ui/callbacks/query.py`
  557→318 lines. Bodies moved verbatim — no behavior change; `app.py`
  registers the new module; the UI-knows-nothing property is untouched
  (no ontology literals, no HTTP, guarded by test_ui.py's source scans).
  The registration test splits into query(10)+builder(3) with identical
  per-wrapper assertions and updated counts. Verified: unit 697 +
  integration 163 + acceptance 86 vs live Neo4j; ruff/mypy clean.
- **S5 — Model-output parsing and prompt resolution stated once.**
  `strip_model_fence()` and `prompt_path()` added to
  `extraction/base.py`. The byte-identical JSON-fence pair
  (`extraction/schema`, `resolution/adjudicate`) and the Cypher variant in
  `cli/evaluate` (tag parameter) now share the strict whole-text policy;
  `nlq/generate`'s lenient line-based stripper is deliberately different and
  stays local, documented as such. Three `PROMPTS_DIR` definitions collapse
  into one resolver; missing-prompt error messages unchanged (paths are
  identical values, pinned by tests). One test re-pointed to the shared
  helper with identical assertions. Verified: unit 696 + integration 163 vs
  live Neo4j; ruff/mypy clean.
- **S4 — The §11 retry policy stated once (metric M2c).**
  `request_with_retry()` in `sources/base.py` is the single transport
  (tenacity: 2 s exponential, factor 2, jitter, 4 attempts, on connection
  errors/timeouts/429/5xx); `sources/base._fetch`,
  `openrouter_client.post_json_with_retry`, the catalogue GET, and the
  Ollama chat call now delegate. Observable behavior preserved exactly:
  per-layer error types and message prefixes (pinned by tests), per-module
  backoff-log attribution, the source layer's UA header, and Ollama's
  headerless non-following requests (`follow_redirects=False` passed
  explicitly). `graph/driver.py` keeps its deliberately distinct
  Neo4j-transient policy. Two tests re-pointed at the shared constants/
  predicate with identical assertions (test_ollama's `_is_retryable`
  import, HTTP_MAX_ATTEMPTS reference). Verified: unit 696 + integration
  163 vs live Neo4j; ruff/mypy clean.
- **S3 — Shared identity constructors for the source layer
  (metric M2b).** `topic_endpoint()`, `address_location()`,
  `coordinate_location()` added to `sources/base.py`; the byte-identical
  address-hash pair (GLEIF/TED), coordinate-digest pair (GDELT/OSM), and
  five topic-endpoint builders (TED/EUR-Lex/Gesetze/OSM/
  transparency-register) now call them. Digest inputs unchanged to the
  byte, so entity_ids — and therefore loader merges — are unchanged;
  the adapter suites pin exact ids and act as the guard. The TED buyer
  digest stays local deliberately: a single-site convention, not a shared
  family. Verified: unit 696 + integration 163 vs live Neo4j,
  ruff/mypy clean.
- **S2 — One canonical assertion constructor for the source layer
  (metric M2a).** `make_assertion()` added to `sources/base.py`; all 11
  source adapters migrated; the 12 local `_assertion`/`_actor_assertion`/
  `_provenance` copies deleted (~205 lines net). Parameter order drift
  between the old copies is why the shared signature is keyword-only for
  `valid_from`/`valid_to`/`recorded_at`. Semantic identity preserved:
  same digest inputs, same `recorded_at` defaults, offeneregister's
  dataset-publication vintage passed explicitly. A positional slip in the
  gdelt migration was caught by its adapter tests before commit.
  Verified: unit 696 passed, integration 163 passed against live Neo4j,
  ruff/mypy clean.


- **Repair — provisioning serialized across processes (operator-instructed;
  metrics M1–M3 unaffected).** Two concurrent `provision()` invocations (api
  startup handler vs worker's first command on a fresh volume) could fail
  with `EquivalentSchemaRuleAlreadyExists`. Provisioners now queue on an
  `:AdvisoryLock` row (source_id `__ontology_provision__`) whose existing
  uniqueness constraint makes lost acquisition races loud; bootstrap of that
  constraint is bounded-retried because it precedes the lock. Guard:
  `test_concurrent_provision_is_serialized` (5/5). Suites: 697/164/86.
  Phase-6 T1 flagged and discharged: graph/schema.py becomes a second
  writer of `:AdvisoryLock` by explicit instruction (D-67b).

- **Outcome — all stop-condition metrics met (D-66).** M1 lint debt 0,
  M2a assertion sites 13→0, M2b digest families 5→0, M2c retry loops 4→1,
  M3 query.py 557→318. Net −37 lines across 35 files with zero behavior
  change (three-suite evidence above per step). A pre-existing provision()
  concurrency race surfaced during live verification — logged as
  [CONFLICT], recommended follow-up, not caused by this branch.

- **S1 — Lint/format debt zeroed (metric M1).** `ruff check` 16→0 errors,
  `ruff format --check` 6 deviating files→0, on `refactor-consolidation`.
  Formatting-only diff plus four long Cypher literals re-wrapped as adjacent
  string literals (semantically identical). Includes the lockfile refresh the
  D-65 `coverage` addition should have carried (`uv.lock` last committed at
  WP-01; pyproject's dev group and the lock disagreed until now). Stop
  condition, scope decision D-66, and task invariants logged in DECISIONS.md.

---

## 2026-08-03 — Phase 11 — WP-40 100% line coverage (operator-instructed)

- **WP-40 — Full line coverage of `src/limes` (6882/6882 statements,
  100%), driven by 321 new/extended unit tests plus integration
  additions.** Operator instruction ("add tests until we have 100% test
  coverage") overrides Doc 2 §12.4's line-coverage non-target; the
  override is logged as D-63. Measurement combines all three suites
  (unit + integration + acceptance, `coverage run --append`), statement
  coverage, `coverage>=7.15` added to the dev group (D-65, approved).
  Coverage by area: all 13 sources adapters and `sources/base.py` (new
  `test_sources_base.py`, extended adapter tests — error branches,
  retry/skip paths, csv field-size failures); `nlq/*`, `resolution/*`,
  `pipeline/*`, `extraction/*`, `graph/*`, `coverage/diagnose`,
  `composition`, `ontology/*`, `api/builder`, `api/models` (extended/new
  unit tests, including loader error paths via the driver raw-session
  seam); CLI command bodies that the subprocess integration tests cannot
  measure (`test_cli_commands.py`: `backup` lifecycle with the compose
  seam stubbed, `reextract`, `ingest-all`, `main()` entry point via
  runpy, `parse_iso_datetime` error branches; extended `test_migrate.py`
  migration-discovery error paths, `test_select_models.py` stage wiring
  and selector routing, `test_evaluate.py` artifact-loader error paths,
  NL-to-Cypher measurement, and the `--resolution`/`--nl2cypher` command
  flags); API exception handlers against the real registered handlers
  (`test_api_handlers.py`: §11 mapping incl. the catch-all and the
  ServerErrorMiddleware re-raise behavior, the startup-fatal
  provisioning path, the builder-translation validation failure; the
  `believed` neighbors path in `test_api_entity.py`); the Dash layer
  (`test_ui_callbacks.py`, `test_ui_components.py`: every pure callback
  branch via the `dash._callback_context.context_value` seam, the
  `register()` wiring and wrapper bodies through a recording fake app,
  all component render branches, `create_app()`, and the UI's remaining
  `api_client` endpoints respx-mocked).
- **Repair in `src/limes/ui/callbacks/query.py` (WP-36 defect found by
  the coverage exercise).** `builder_hop_change` decoded the hop index
  with `triggered_index("builder")`, but every hop control's pattern id
  is `{"type": "builder-rel"|"builder-dir"|…, "index": n}` — the
  exact-type match never succeeds, so every hop-control interaction
  raised `PreventUpdate` and the whole callback was dead in production.
  The index now decodes from the same decoded control type (D-62b).
- **Fix of the phase-10 documented pre-existing failure.** The WP-02
  `test_config.py` missing-key test now forces `Settings(_env_file=None)`
  via an autouse fixture, so the suite passes regardless of a `.env` at
  the CWD (D-64) — resolving the phase-10 changelog's "not fixed here"
  note.
- **Pre-existing, not touched here:** 16 E501 line-length violations in
  `test_loader.py`, `test_lookups_cross_process.py`, `test_archive.py`
  and 10 unformatted files (incl. `src/limes/graph/lookups.py`) predate
  WP-40 (38 E501s and 10 unformatted at HEAD); only files touched by this
  package were formatted, ruff-checked, and mypy-clean.

## 2026-08-03 — Phase 10 — WP-39 acceptance test suite (phase-10-v1.0.0, in work)

- **WP-39 — Acceptance test suite.** `tests/acceptance/` — 86 tests across
  27 files, one mechanical test per acceptance criterion AC-01…AC-44, plus
  the meta-test `test_ac00_meta_coverage.py` that fails when any criterion
  loses its test. `conftest.py` inherits the disposable Neo4j container
  from the integration suite (`pytest_plugins`) and provides the
  module-scoped `populated_graph` fixture, which builds graph state
  through the production ingestion path — `execute_run` over the recorded
  GISCO, GLEIF, and feed fixtures with only the network boundary stubbed
  (fixture fetches, respx-mocked paid endpoints, injected fake spaCy
  models; Doc 2 §12.2 rule 1). Coverage by area: config/ontology/schema
  (AC-01…AC-03), all 13 adapters from recorded fixtures with attribution
  (AC-04), loader bitemporal semantics (AC-05…AC-10), gate and ingest
  status (AC-11), extraction cache and evidence spans (AC-12, AC-13),
  governor ceiling and envelope metering (AC-14, AC-15), resolution bands
  and unlink (AC-16, AC-17, AC-19), the API write surface with an
  obfuscated-write corpus (AC-18), every validation code and plan-gate
  rejection produced by crafted queries against the real EXPLAIN plan
  (AC-20, AC-21), diagnosis and coverage (AC-22, AC-23), builder
  rejections (AC-24), reference questions against an empty graph (AC-25),
  NL/Cypher persistence and the UI interaction contract (AC-26…AC-30),
  evaluate's regression gate (AC-31), the §13.4 memory caps (AC-32, the
  testable proxy for the backfill memory ceiling), zero-paid-call rebuild
  (AC-33), compose port topology (AC-34), the personal-artifact disclaimer
  (AC-35), select-models stages (AC-36, AC-37), registry and composition
  root greps (AC-38, AC-40, AC-41), cross-process lookups via subprocess
  (AC-39), window resolution (AC-42), the four-band resolver conversion
  (AC-43), and `tools/check_docs.py` (AC-44).
- **Repair in `src/limes/graph/driver.py` (WP-33 defect found by AC-21).**
  `_parse_plan` read the row estimate from a top-level `estimatedRows`
  key that the 2026.x server never emits (the estimate is nested under
  `args.EstimatedRows`), so `OPERATOR_ROWS_EXCEEDED` and
  `TOTAL_ROWS_EXCEEDED` silently never fired — two of §8.10's five
  rejections were dead code. Verified against a live 2026.06 container
  (max=0/total=0 for every plan); the parser now reads `args.EstimatedRows`
  with the legacy key as fallback. The AC-21 crafted queries (eight chained
  UNWINDS for the operator ceiling; a sixteen-branch capped UNION for the
  total ceiling) now produce both rejections. Decision D-62 in
  DECISIONS.md.
- Pre-existing finding, not fixed here (outside WP-39 scope): the WP-02
  unit test `test_config.py::test_load_settings_missing_required_key_names_it`
  fails when the repository's own `.env` exists — the dotenv fills the
  key the test removes. The AC-01 acceptance test is robust to this by
  running in a subprocess with a clean working directory.

## 2026-08-03 — Phase 9 delivered — phase-9-v1.0.0 (WP-37, WP-38)

- **WP-37 — Docker images and Compose topology.** `docker/api.Dockerfile`,
  `docker/ui.Dockerfile`, `docker/worker.Dockerfile` over a shared
  dependency layer (Python 3.12 slim, `uv export --frozen` + `uv pip
  install --system` — no virtual environment inside an image, D-59; the
  api and ui exports prune the two spaCy model wheels, only the worker
  installs them, G3). `docker-compose.yml` (base: four services, one
  network, named volumes `neo4j_data`/`neo4j_logs`/`archive`, no published
  ports — AC-34; Neo4j runtime per §13.4; the `limes` user created by a
  boot wrapper over the stock entrypoint, the [CONFLICT] resolution; the
  worker mounts gold_set rw, the archive, the docker socket and the
  compose files for `limes backup`, and `.env` rw for the model pins,
  D-57; configuration delivered by the `.env` mount and the app's dotenv
  read — compose `env_file` provably dead-letters the pins) and
  `docker-compose.override.yml` (loopback `127.0.0.1:8050` for the UI only,
  source mounts, api reload, debug logging). `.dockerignore` added.
- **WP-38 — Makefile and bootstrap.** Full target set replacing the WP-01
  stub: `up`, `down`, `bootstrap-db` (no-op per C-01), `ingest`,
  `ingest-all`, `backfill`/`reextract` (BUDGET-guarded), `select-models
  ARGS=…` (the `make --` form is broken GNU make syntax, D-60),
  `evaluate`, `migrate`, `backup`, plus `stamp-embeddings` (the §13.3
  one-shot embedding backfill wired by this WP per the WP-25a contract,
  D-56). The `limes` console script registered in `pyproject.toml` per the
  assignment in `cli/main.py`. README bootstrap rewritten to the full
  §13.3 sequence with the ordering constraints. `tools/smoke_test.py` runs
  the paid-free bootstrap core on a clean host and asserts the phase's
  guarded invariants G1–G4.
- Decision ledger: the `[CONFLICT]` (no documented production mechanism
  creates the `limes` Neo4j user) resolved by the operator in favor of the
  entrypoint wrapper; D-55…D-61 recorded (healthcheck, `.dockerignore`,
  `migrate` variable, `stamp-embeddings`, worker docker CLI/socket and the
  `.env`-by-mount config delivery with the pydantic shadowing evidence,
  factory-form api CMD, `uv export` dependency layer, and the three
  compose wiring facts found in live verification: CMD dropped on
  entrypoint override, trixie's missing compose plugin, and the
  `stop_grace_period` requirement).

## 2026-08-02 — Phase 8 delivered — phase-8-v1.0.0 (WP-36 Dash UI)

- **WP-36 — Dash UI.** `ui/api_client.py` (one function per §6 endpoint,
  `LIMES_API_BASE_URL` from the environment only — never `Settings`, never
  `.env`, so the UI holds no credentials, D-09; `ApiError` with the §6
  envelope on non-2xx), `ui/layout.py` (one exploration screen with the
  three synchronized panes, the console, the generated builder container,
  search, saved-query list, budget indicator and system-status panel; all
  state in `dcc.Store`s per §8.13), `ui/components/*.py` (network via
  dash-cytoscape with the AC-27 neighborhood merge; map via dash-leaflet
  with markers for schema-derived coordinate-bearing nodes; timeline via
  plotly with a rangeslider brush; console; schema-generated builder with
  domain/range-admissible options; coverage panel; provenance panel with
  the originating sentence), `ui/callbacks/*.py` (selection sync and the
  one-cycle three-pane render; the three run paths plus boot/search/saved-
  query actions; the brush → temporal-filter → re-query chain), and
  `ui/app.py` (Dash application, `python -m limes.ui.app` entry point).
  AC-27 (node click expands one hop through `/entity/{id}/neighbors`
  without re-running the original query), AC-28 (edge selection shows full
  §5.6 provenance plus the originating sentence when the evidence document
  exists — bounded by the API surface, D-10), AC-29 (all three panes react
  to a selection change and to the timeline brush within one interaction
  cycle; the brush re-queries with `as_of` = the brush's right edge, D-11).
  The UI holds no credentials and performs no database access (grep guard),
  contains no type name, relation name, or Cypher fragment literal (AST
  guard against the loaded ontology), and its builder is generated from
  `/builder/schema` at runtime.
- 13 integration tests in `tests/integration/test_ui.py`: the AC-27/28/29
  interactions as direct callback invocations with recorded API fakes,
  schema-admissibility of every builder option against `Ontology.permits`,
  the two source guards, the run paths and boot load, and the `api_client`
  seam against a real uvicorn process (subprocess) serving the real
  application against the disposable container.

## 2026-08-02 — Phase 7 delivered — phase-7-v1.0.0 (WP-32…WP-35)

Approved by the human (DECISIONS.md, 2026-08-02) and merged to `main`,
pushed. Delivered on branch `wp-32-35-query-api`.

- **WP-32 — Query API foundation.** `api/main.py` (FastAPI app, startup
  handler, `X-LIMES-Ontology-Version` middleware, §6 error envelope, §11
  HTTP mapping), `api/deps.py` (dependency injection; `NlqContext` built
  lazily), `api/models.py` (`GraphResult`, `CoverageReport`, `Diagnosis`,
  `EntityRef`, `EdgeRef`, `NlqOutcome`, `BuilderSpec`, plus the row→result
  conversion), `api/builder.py` (`project_for_builder`), and the seven
  non-query routers: health, ontology (+versions), entity (+neighbors with
  relation and `as_of`/`believed` temporal filters via the §5.7
  fragments), search (fulltext over `entity_names`), sources, cost/ledger,
  ingest/status. Startup provisions (downgrade guard, AC-01) and verifies
  Neo4j reachability; unreachable does not abort startup — `/health`
  reports 503.
- **WP-33 — NL-to-Cypher service.** `nlq/generate.py` (prompt load by
  version, delimited question, feedback verbatim, code-fence strip),
  `nlq/validate.py` (a real Cypher tokenizer — comments, strings, and
  backticked identifiers are single tokens, so a write hidden in one is
  data, not syntax — plus clause walker, pattern walker with direction
  awareness, all seven §8.10 validation codes, LIMIT injection,
  partial-verification notes), `nlq/plan.py` (plan gate: cartesian/rows
  from EXPLAIN, variable-length bounds from the query text), `nlq/service.py`
  (`answer()` with exactly one regeneration), and the prompt
  `nl2cypher_v1.0.0.md` (no example questions, NG-08).
- **WP-34 — Coverage and diagnosis.** `coverage/report.py`
  (`report_for_relations`: graph-wide counts, contributing sources, refresh
  stamps) and `coverage/diagnose.py` (`diagnose`: clause decomposition via
  the shared tokenizer, first-empty-clause naming, plain-language note).
- **WP-35 — Query routers.** `routers/query.py` (`POST /query/cypher`,
  `/query/nl` with `:SavedQuery` persistence per FR-14, `/query/builder`
  with precise AC-24 rejections), `routers/coverage.py`, and
  `routers/saved_queries.py` — the sole writer of `:SavedQuery` and the
  only module in `src/limes/api/` with write tokens (AC-18 grep verified).
  The builder translation parameterizes every filter value and temporal
  instant and composes the §5.7 temporal fragments.
- **AC-18 enforcement.** Grep verification finds write tokens only in
  `saved_queries.py`; a write-attempt corpus (including obfuscated forms
  and comment-embedded write text that must pass) runs against the live
  API. AC-20, AC-21, AC-22, AC-23, AC-24, AC-26, AC-28 (partial), AC-30
  guarded by tests; Trace 3 (`POST /query/nl`) runs end-to-end against the
  test container with the paid-inference client stubbed at the
  composition-root seam — no live call, no ledger write (the same
  no-live-network rule as every other test).
- **Guard-test repair (D-47):** the AC-40 grep carries the §15.2/§8.15
  exemption for `api/main.py`'s driver construction.
- Verification: `ruff check src/limes/`, `mypy src/limes/`, and
  `python tools/check_docs.py` clean; full suite **525 passed** (437
  baseline + 88 new: 33 unit, 55 integration) against a disposable Neo4j
  container.

---

## 2026-08-02 — Phase 6 delivered — phase-6-v1.0.0 (WP-28…WP-31)

Approved by the human (DECISIONS.md, 2026-08-02) and merged to `main` as
`753c955`, pushed. The halted phase resumed with the loader lookup-row
batching repair (above): the live Trace 1 verification now passes, all 12
guarded invariants (G1–G12) are green, and the four triggered paths (T1–T4)
hold against the phase's diff. One roadmap verification remains
operator-gated: the live `backfill --source feeds` run needs the operator's
OpenRouter key and spends budget; its fixture-based end-to-end test is
green. Pre-existing `tests/` ruff baseline deviations remain flagged, not
fixed (D-27 precedent).

---

## 2026-08-02 — Phase 6 [CONFLICT] repair: loader lookup-row batching

The halted phase resumes per the human's decision (DECISIONS.md, 2026-08-02,
branch a): the WP-07 loader no longer writes a record's whole lookup list in
one transaction. `graph/loader.py::load` (v1.2.0) chunks `lookup_rows` at
`BATCH_SIZE`; chunk *i* rides with assertion batch *i* and overflow chunks
each run in their own transaction, so every transaction carries at most 500
assertions and at most 500 lookup rows (D-46).

- New guard `tests/integration/test_loader.py::test_lookup_rows_are_batched_across_transactions`
  — spies per-transaction postal statements through the documented
  `GraphDriver._driver` seam: > `BATCH_SIZE` rows ⇒ multiple transactions,
  none exceeding `BATCH_SIZE`, all rows materialized.
- Full suite re-run: **437 passed** (436 + the new guard), `ruff`/`mypy`
  clean on the touched modules.
- **Live verification (the failed roadmap criterion, re-run):**
  `limes ingest --source gisco_nuts` against a disposable Neo4j container
  with the production §13.4 memory configuration (heap 2G, page cache 2G,
  transaction cap 512m, timeout 120s) fetched the live GISCO files
  (NUTS hierarchy + the 127 MB postcode correspondence), normalized
  802,841 lookup rows, and loaded them in bounded transactions —
  `:PostalCode` nodes exactly 802,841, `nodes_created=804812`,
  `assertions_written=1932`, `errors=0`, `:IngestionRun` closed, advisory
  lock acquired and released. The prior failure mode (one 300k-row
  transaction timing out at 120s) did not recur; the ~6.5-minute load time
  is the accepted bounded-transaction cost (D-46).
- Ledger integrity: D-43, D-44, D-45 (decided before the halt, referenced
  by the CLI code) were logged at resume; the repair's decision is D-46.
- Baseline deviation, not introduced here (D-27 precedent, flagged not
  fixed): `tests/integration/test_loader.py` fails `ruff format --check`
  and carries 14 pre-existing E501 lines on pristine main.

---

## 2026-08-02 — Phase 6 (WP-28…WP-31) — halted at [CONFLICT], not delivered

The phase's work products exist on branch `wp-28-31-cli-and-evaluation`
(unmerged) and their suites are green, but the phase is **halted** per the
human's decision (DECISIONS.md, 2026-08-02): the roadmap's live
verification `limes ingest --source gisco_nuts` fails against the live
GISCO postcode file because the delivered WP-07 loader writes all ~300k
lookup rows in one transaction (`graph/loader.py:112-118`, `:312-324`).
No phase version was presented and no approval was requested.

What exists on the branch (all 436 tests green, `ruff`/`mypy`/`check_docs`
clean):

- WP-28 — CLI core: `cli/main.py` (Typer app, `:AdvisoryLock` lifecycle —
  acquire/release/reclaim, cross-process refusal proven), `cli/ingest.py`
  (ingest, ingest-all with enrichment-only skip), `cli/backfill.py`
  (`--days` → explicit window, mandatory `--budget`), `cli/reextract.py`
  (`--prompt-version` flows into Settings; defaults to unstructured
  sources), `cli/backup.py` (compose stop → `neo4j-admin database dump` →
  start → reachability, timestamped archive dump; real-lifecycle test).
- WP-29 — `cli/select_models.py`: provisional stage (catalogue filtering
  by §8.7.2 criteria, ranking, operator confirmation, `.env` pins, no gold
  set read — AC-36) and measured stage (gold-set ≥ 1.0.0 refusal, per-role
  harness scores, impact report without re-extraction or index rebuild —
  AC-37). `composition.extractor_for` added as the per-candidate extractor
  construction point.
- WP-30 — `cli/evaluate.py` (extraction P/R/F1 per relation with §12.5
  multiset semantics, baseline gate at 0.05 — AC-31, `:GoldSetItem`
  writes, `--resolution` recall@10/accuracy, `--nl2cypher` provisional
  validation-pass rate, AC-25 reference-question check); `gold_set/`
  (schema, 2 placeholder items, 100-pair calibration set with exact
  40/40/20 and 50/50 counts, empty baseline, changelog);
  `reference_questions/questions.yaml` (5 questions with ontology-valid
  reference Cypher).
- WP-31 — `cli/migrate.py` (stamped-version routing: fresh/already-at/
  downgrade/additive/breaking; numbered migrations with `TO_VERSION` +
  `upgrade(driver)`), `ontology/migrations/0001_initial.py`.

---

## 2026-08-01 — WP-26 (Composition root)

- `composition.py`: the single module that constructs every component in
  dependency order, once per process (AC-40 — repo-wide grep proves no
  other module constructs a driver, registry, archive, governor, client,
  extractor, or gate). `build_run_context(settings, *, needs_inference,
  budget_eur=None)`: ontology, driver, idempotent `provision()` with the
  downgrade guard, default registry, archive, governor (monthly, or an
  envelope when `budget_eur` is given); `needs_inference` gates spaCy model
  loading and extractor construction (AC-41 — a structured-only build loads
  no model and leaves the inference slots None). `build_nlq_context` for
  the API path. Context types follow the D-22/D-28 precedent: `RunContext`
  stays in `resolution/resolve.py`, `GateContext` in `pipeline/gate.py`;
  `NlqContext` is defined here (§8.15 home). `embedder_for(settings,
  client)` is the loader-embedder wiring point D-26 named: dimension-
  checked, L2-normalized, None when no client exists.
- The §8.7.1 protocol declares a settable `model_id`, WP-22's extractor a
  read-only property — the seam site narrows with a `cast` and a why-
  comment (D-41); the spec block keeps its literal shape.
- 9 integration tests: AC-40 grep guard, AC-41 inference gating (with
  `spacy.load` made to explode on a structured build), provision-on-every-
  build, frozen contexts, envelope governor, `embedder_for` wiring, and
  clean import circularity.

## 2026-08-01 — WP-27 (Pipeline run orchestration + window resolution)

- `pipeline/window.py`: `resolve_window(spec, adapter, source_node,
  settings, now=None)` — explicit `since` wins; an incremental source
  anchors at `Source.last_success_at`, a never-run one at
  `now − LIMES_BACKFILL_DAYS_UNSTRUCTURED`; a non-incremental source is a
  full load `(None, None)` (AC-42). `settings`/`now` are the D-40 additions
  the §8.6.2 signature cannot reach.
- `pipeline/run.py`: `RunSpec` and `execute_run(spec, ctx)` — the §15.3
  traces 1 and 2: `:Source` MERGE and `:IngestionRun` lifecycle (the two
  node types run.py owns), registry-based window, fetch → archive
  (content-addressed, `content_hash` re-stamped from `ArchiveStore.put`) →
  normalize → structured records validate and load; document records gate
  (cache-hit/gate-out counted with reason), extract, cache, resolve, load
  with the wired embedder. §15.2 provenance: `source_id`/`source_trust`
  stamped from the registry on every assertion; the resolver's five
  pipeline-known intermediates re-stamped before load and `assertion_id`
  recomputed with the real `source_id` (D-29) — the intermediates never
  reach the graph. The D-20 per-feed trust seam is keyed on
  `RawRecord.source_url` (the feed's URL — `doc.url` is the entry link and
  would never match).
- Failure semantics (§8.6.1): record-level parse errors counted in
  `errors` and skipped; fetch/config failures abort with the record closed;
  `BudgetExhausted` closes the run cleanly — `finished_at` set,
  `last_success_at` untouched — logs the queued remainder, and re-raises
  (AC-14). `cost_eur` is the governor `remaining()` delta (D-38). Reextract
  (D-39) retracts only the source's prior assertions for the document that
  the new extraction did not reproduce — after extraction and resolution
  succeed, so a failed re-extraction never destroys the prior record.
  `cache.put` runs only after the document's load succeeded (D-38).
- SAME_AS semantics documented (D-42): first-run deterministic mentions of
  backbone-absent entities carry no link — the loader materializes after
  resolution by the trace order, and the resolver may not create entity
  nodes (AC-17); the structured backbone pre-loads the LEI space and a
  version-change reextract creates the links on the second pass.
- 7 window unit tests and 9 pipeline integration tests: Trace 1 end-to-end
  with the GISCO adapter, AC-05 re-ingest (zero new nodes, skip count
  reported), record-level error counting, fetch-abort with the record
  closed and `last_success_at` untouched, `:Source`/`:IngestionRun`
  durability; Trace 2 end-to-end with the feeds adapter, per-feed trust
  override, provenance never carrying the resolver's intermediates, gate-
  out counting, budget exhaustion closing the run, cache-hit re-ingest,
  and reextract relinking plus superseded retraction.

---

## 2026-08-01 — WP-25 (Entity resolution)

- `resolution/keys.py`: `deterministic_key` — the mention-carried key honored
  only when declared for the type, plus a conservative surface-pattern table
  whose produced values exactly equal the structured adapters' emitted key
  values (LEI, QID, CELEX, BGBl citation with periodikum-dot normalization,
  TED notice, transparency-register id, content hash). Formats without a
  canonical surface form (register numbers with court suffixes, bare-digit
  ids) are excluded: a wrong key costs a wrong identity.
- `resolution/blocking.py`: `embed` (per-process cache keyed by text and
  model, L2-normalized with the dimension contract) and `candidates`
  (read-only vector-index query, type-filtered, k = limit×5 pre-filter).
  **Finding:** the engine's cosine index reports `(1 + cosine) / 2`, not the
  cosine — `candidates` converts back to cosine space, or the §8.8.3
  thresholds would auto-link at a true cosine of only 0.86.
- `resolution/adjudicate.py`: one pairwise call (v1.0.0 prompt) of the
  mention against its top candidate, the remaining candidates riding in the
  context slot; schema-validated response, confidence capped at 0.90; a
  false verdict, malformed response, or schema violation is `(None, 0.0)`
  and the caller mints, each logged.
- `resolution/link.py`: deterministic `mention_id` (MERGE-idempotent across
  re-extraction), `:Mention` per endpoint with §5.8 offsets, scored
  `SAME_AS` with `method`/`score`/`decision_at`/`retracted_at`; `unlink`
  retracts through a write session (the statement writes while returning a
  count — `GraphDriver.read` would refuse it); re-linking re-activates.
- `resolution/resolve.py`: `RunContext` (§8.15 shape, defined here per the
  D-22 precedent, consumed by WP-26), `ResolutionStats`, and
  `resolve_assertions` — per unique (type, surface): deterministic key →
  Wikidata enrichment (only types declaring `wikidata_qid`, cached, network
  failure = counted miss) → embed + candidates → §8.8.3 thresholds (margin
  is top minus second, second zeroed when a single candidate) → deterministic
  mint id. The resolver never writes an entity node; minted mentions get no
  `SAME_AS` (the node does not exist until the loader runs). Provenance
  contract: the resolver stamps what its context determines; `source_id`,
  `source_trust`, model/prompt/schema versions are type-satisfying
  intermediates that `execute_run` re-stamps before load per §15.2, which
  also recomputes `assertion_id`.
- 30 unit tests (keys, blocking, adjudicate) and 5 integration tests
  (AC-16 short-circuit with zero reads and zero paid calls; AC-17 four-band
  routing incl. the `≥ 0.93`-with-margin-`< 0.05` trigger and the mint
  branch writing no entity node; AC-19 unlink retraction with assertion
  attribution intact; AC-43 conversion, mention policy, and stats) — the
  index populated through the production `load` path with an injected
  embedder (WP-25a resume gate).

---

Closes the seam conflict found while starting WP-25: the §5.3 vector index
over `:Entity.label_embedding` had no registered writer (§15.2, verified by
repo-wide search). Human decision (DECISIONS.md 2026-08-01): the fix is a
missing stamp in the §5.6 merge contract, upstream at one choke point.

- `graph/embeddings.py`: `normalize_embedding` — unit L2 norm with optional
  dimension check, the single write-side enforcement of the §5.3 cosine
  contract; zero vectors fail loudly.
- `graph/queries.py`: `merge_entity` stamps `label_embedding = $label_embedding`
  on `ON CREATE` only — `ON MATCH` never touches it, mirroring the stored
  label's immutability (AC-09) — plus the read/stamp statements for the
  backfill.
- `graph/loader.py`: `load(..., embedder=None)` — one read per batch
  establishes which endpoints have no node yet; only those labels are
  embedded (never re-embedding existing nodes); the loader normalizes
  defensively; `embedder=None` writes nulls with a logged line.
  `stamp_missing_embeddings(driver, embedder, batch_size=500)` — the one-shot
  backfill over `label_embedding IS NULL`, idempotent, the only path that
  fills a null.
- Documentation set: Technical Specification v2.1.0 (§5.2, §5.3, §5.6, §8.3,
  §13.3, §15.2, revision history), Implementation Roadmap v2.1.0 (WP-25a
  entry; phase 4, dependencies, critical path, file ownership updated),
  Design Document companion references, README and AGENTS.md filename
  references; `tools/check_docs.py` external-type set gains `Callable`.
- 6 unit tests (normalization contract) and 8 integration tests through the
  production `load` path (ON CREATE stamping, re-merge immutability, no
  re-embedding, nulls, backfill exactness and idempotency, embedder contract
  violations, defensive normalization).
- Baseline deviation discovered, left untouched (out of scope): `ruff format
  --check` fails on `src/limes/graph/lookups.py:28` on the pristine main.

---

## 2026-08-01 — WP-24 (Gate: spaCy NER, passage selection, idempotency)

- `pipeline/gate.py`: `GateContext` (settings, driver, nlp_de, nlp_en — the
  §8.15 shape, defined here for WP-26 to construct), `gate_document` (cache
  short-circuit first, then spaCy NER with date/number labels filtered, then
  passage selection; `cache_hit` / `unsupported_language` /
  `below_mention_threshold` reasons, every rejection logged — AC-11), and
  `select_passages` (the pure mention-threshold half). The label filter set
  is a named refresh-point constant.
- `pipeline/passages.py`: dependency-free `split_sentences` and
  `window_passages` (merged overlapping windows with exact document offsets —
  `text[doc_start:doc_end] == text`, the invariant the extractor's
  evidence-span mapping anchors to).
- `pipeline/idempotency.py`: `is_already_extracted` — the zero-cost
  short-circuit over `cache.exists` (AC-12 partial).
- 9 unit tests with the real installed de/en spaCy models; cache-hit and
  zero-passage paths exercised with driver stubs.

## 2026-08-01 — WP-23 (Extraction cache)

- `extraction/cache.py`: `:ExtractionCacheEntry` write/read/exists keyed by
  `SHA-256(content_hash | prompt_version | schema_version | model_id)` —
  deterministic across processes (proven by a subprocess test), version
  triple in the key (DD-08: a prompt/schema/model change is a miss, AC-12).
  The cache is the sole writer of the node type (§15.2). Full-rebuild test
  shows every document short-circuits with zero paid calls (AC-33 partial).
- 8 integration tests against the disposable Neo4j container.

## 2026-08-01 — WP-22 (Extractor: protocol, OpenRouter client, schema, prompts)

- `extraction/base.py`: `Extractor` protocol, `ExtractionResult`, shared
  batching (`batch_passages` — count and token bounds, oversized passage
  stays its own batch, never dropped) and `build_extraction_messages`
  (passages inside explicit `<PASSAGES>` delimiters, §7.5).
- `extraction/openrouter_client.py`: the single `OpenRouterClient` for
  chat/embeddings/catalogue; `governor.check` before and `commit` after every
  request (the only module writing `:CostLedgerEntry`, §15.2); ledger entries
  only for attempts that returned token usage; §11 retry policy (2s
  exponential jitter, max 4, on connect/timeout/429/5xx — never other 4xx);
  API key only ever in the Authorization header, never a log line; pricing
  from the model catalogue with a conservative, always-logged fallback
  (D-23).
- `extraction/schema.py`: versioned `EXTRACTION_SCHEMA` (additionalProperties
  false throughout) and `parse_extraction_response` — schema, ontology
  relation/type validation, passage-local → document offset mapping, and the
  AC-13 evidence-span check (rejected when the mapped span contains neither
  surface, D-21). Stable rejection reason prefixes for counting.
- `extraction/openrouter.py`: `OpenRouterExtractor` — per-version prompt
  loading (a missing prompt file fails loudly), schema-version validation,
  per-batch calls merged into one per-document `ExtractionResult` (D-24).
- `extraction/ollama.py`: `OllamaExtractor` — laptop-only local path (C-05),
  same protocol and parsing, no governor/ledger, §11 retries.
- `extraction/prompts/extraction_v1.0.0.md` and
  `extraction/prompts/adjudication_v1.0.0.md` (the latter consumed by WP-25).
- 34 unit tests (retry policy, redaction, governor ordering, budget refusal
  without a request, batching, every rejection reason) and 4 integration
  tests (AC-13 across the full extractor, AC-12 partial via a pre-populated
  cache).

## 2026-08-01 — WP-21 (Unstructured adapters: GDELT + feeds)

- `ontology/feeds.yaml`: the curated feed set — Commission RAPID,
  Bundesregierung press releases (0.70), tagesschau, EUobserver (0.60);
  URLs are the named refresh point.
- `sources/gdelt.py`: `GdeltAdapter` (trust 0.50) — one 15-minute event file
  per window slot, sequential; `Event` nodes (D-10 multi-key identity,
  stampable `source_event_id`), directional `ACTOR_IN`/`TARGET_OF` (Doc 1
  §5.4) typed by GDELT's own actor type codes (GOV/MIL/COP/JUD →
  PublicBody, BUS → Corporation; state actors are counted skips — D-18),
  `OCCURRED_IN` to `Country` (ISO2) or coordinate-hash `Location` (D-13
  rounding); one per-file `DocumentPayload` with the event-vintage
  `published_at`.
- `sources/feeds.py`: `FeedsAdapter` (trust 0.60) — per-entry deterministic
  JSON envelopes from `feedparser` (D-19: entry-unique content hashes),
  HTML body extraction, declared-language-wins detection (D-25), undated
  entries fall back to the fetch instant with a count, per-feed trust
  override exposed as `trust_rank_for` for WP-27 (D-20); config defects are
  `ConfigurationError` at construction.
- Two registry lines; 21 unit tests, respx-mocked, no live network.

---

## 2026-08-01 — WP-20 (OffeneRegister adapter)

- `sources/offeneregister.py`: `OffeneRegisterAdapter` (trust 0.30, lowest
  deliberately). The vintage rule: `recorded_at` on every assertion is the
  dataset's publication date from the metadata record, never the ingestion
  timestamp — and a data record normalized without a prior metadata record is
  refused with `SourceParseError` rather than wall-clock-stamped (DD-15).
  Metadata date is in-process instance state within one run (C-07 concerns
  cross-process state); `DIRECTOR_OF` from officer records with start/end
  intervals; register-number Corporation keys; German officer names verbatim.
- 10 unit tests including the refusal path and `recorded_at != fetched_at`.

## 2026-08-01 — WP-19 (OSM adapter)

- `sources/osm.py`: `OsmAdapter` (trust 0.75) — Overpass query over the
  German bounding box for KRITIS-tagged elements; `Asset` (OSM ID keys),
  `OPERATES` (operator), `LOCATED_IN` via the postal-code lookup only (region
  assignment is a lookup, never geometry), standalone KRITIS `Topic` and
  coordinate-hash `Location` entities. Ontology-gap reading documented: no
  Asset→Topic and no Asset→Location edge exists, so sectors and points are
  represented as standalone nodes with the raw payload in the archive.
- 8 unit tests, respx-mocked.

## 2026-08-01 — WP-18 (Wikidata adapter, enrichment only)

- `sources/wikidata.py`: `WikidataAdapter` with `enrich(entity_type, label)
  -> WikidataMatch | None` — wbsearchentities + wbsgetentities (P31 class
  filter per a closed type→class map), exact-label match only, `None` on any
  ambiguity (never guessing). `fetch`/`normalize` raise `NotImplementedError`;
  registered in `build_default_registry` as enrichment-only.
- 11 unit tests, respx-mocked.

## 2026-08-01 — WP-17 (Gesetze im Internet adapter)

- `sources/gesetze_im_internet.py`: `GesetzeImInternetAdapter` — TOC
  (`gii-toc.xml`, verified live) then per-law `xml.zip` (BJNR member);
  `LegalAct` keyed by the Bundesgesetzblatt citation from the XML's
  `fundstelle` (`BGBl I 2000, 2045`), `ABOUT_TOPIC`/`APPLIES_TO` to
  source-namespaced `topic:Sachgebiet:*` topics where the XML declares them.
- 10 unit tests, respx-mocked.

## 2026-08-01 — WP-16 (Bundestag DIP adapter)

- `sources/bundestag_dip.py`: `BundestagDipAdapter` — DIP API (operator API
  key accepted via constructor, no config key added; 401 surfaces honestly as
  `SourceFetchError`); `Person` (Bundestag ID keys), reified `Office` nodes
  (body+title+interval identity, DD-13), temporal `HOLDS_OFFICE`/`OFFICE_AT`
  and `MEMBER_OF`; Wahlperiode start dates from a documented refresh-point
  constant.
- 10 unit tests, respx-mocked.

## 2026-08-01 — WP-15 (Transparency Register adapter)

- `sources/transparency_register.py`: `TransparencyRegisterAdapter` — export
  XML; `InterestGroup` (TR IDs), `MEMBER_OF` (head persons), `LOBBIES_FOR`
  to source-namespaced `topic:EU_TR:*` interests, `MET_WITH` for declared
  meetings.
- 7 unit tests, respx-mocked.

## 2026-08-01 — WP-14 (TED adapter)

- `sources/ted.py`: `TedAdapter` — notice search API (POST, shared retry
  policy) then per-notice XML; `Contract` (TED notice IDs), `PublicBody`
  buyers (stable `ted_buyer_id` surrogate digest), `AWARDED_TO`/`BUYER_OF`/
  `ABOUT_TOPIC` (CPV), `HEADQUARTERED_IN`+`LOCATED_IN` region assignment via
  the postal lookup (BUYER_NUTS preferred when present).
- 10 unit tests, respx-mocked.

## 2026-08-01 — WP-13 (FSD adapter)

- `sources/fsd.py`: `FsdAdapter` — consolidated XML; the three-way sanction
  decomposition (TARGETS, IMPOSED_BY, ESTABLISHED_BY as separate assertions,
  Doc 1 §5.4); Sanction key `("fsd_id", "<id>:<regime>")`; regime→IGO
  mapping (EU→Q458, UN→Q1065); rotating public token isolated in the
  `FSD_URL` constant.
- 15 unit tests, respx-mocked.

## 2026-08-01 — WP-12 (EUR-Lex adapter)

- `sources/eurlex.py`: `EurlexAdapter` — Cellar SPARQL (verified live),
  window compiled into the query; `LegalAct` (CELEX keys), `ADOPTED`
  (closed author→QID map), `AMENDS`/`REPEALS`/`CITES` (non-temporal),
  `ABOUT_TOPIC`/`APPLIES_TO` to `topic:EuroVoc:*`.
- 8 unit tests, respx-mocked.

## 2026-08-01 — WP-11 (GLEIF adapter)

- `sources/gleif.py`: `GleifAdapter` — golden-copy zips (entity +
  relationships CSV); `Corporation` (LEI keys), `HEADQUARTERED_IN` to
  address-hash `Location` nodes, `SUBSIDIARY_OF`, `OWNS_STAKE_IN` gated on a
  positive direct percentage, `LOCATED_IN` via `postal_lookup` (misses
  counted, never guessed).
- 10 unit tests, respx-mocked.

## 2026-08-01 — WP-10 (GISCO/NUTS adapter)

- `sources/gisco_nuts.py`: `GiscoNutsAdapter` — verified live files: the
  2024 NUTS hierarchy CSV (level from `NUTS_ID` length, parent by prefix,
  country row from the 2-char id) and the postcode correspondence at
  `/v2/pcode/csv/` (mixed single/double quoting handled by quote
  normalization); `AdministrativeRegion`/`Country`/`PART_OF_REGION` plus
  `LookupRow(kind="postal_code")` — the first cross-process reference data
  (C-07).
- 8 unit tests, respx-mocked, fixtures from real file rows.

## 2026-08-01 — WP-09 (Source adapter protocol, registry, normalizer)

- `sources/base.py`: `SourceAdapter` protocol (§8.5.1, runtime-checkable),
  shared fetch helpers with the §11 retry policy (GET + POST, 2s→factor
  2→jitter, 4 attempts, 429/5xx/connect/timeout only), `ONTOLOGY_VERSION`
  constant (single bump point for WP-31), deterministic `entity_id` and
  `assertion_id` schemes (cross-run idempotency, AC-05).
- `sources/registry.py`: `SourceRegistry` (`get` names unknown + registered
  sources, AC-38) and `build_default_registry` — the authoritative source
  set; no import-time self-registration.
- `pipeline/normalize.py`: `detect_language` (stopword heuristic, no new
  dependency), `normalize_timestamp` (day-first European default, naive→UTC),
  `extract_text_from_html`, `extract_text_from_xml`.
- 17 unit tests.



- `graph/lookups.py`: `postal_code_to_nuts` per §8.16 — graph query plus
  in-process LRU cache; misses return `None` and are cached; the
  correspondence itself lives in `:PostalCode` nodes, never module state
  (C-07, DD-20, AC-39).
- 5 integration tests: hit, miss-without-raise, cache hits proven by read
  counts, LRU eviction, and a real subprocess crossing the process boundary
  (Doc 2 §12.2 rule 2).

## 2026-08-01 — WP-07 (Graph loader)

- `graph/loader.py`: `load` (batches ≤500 assertions, §5.6 semantics: node
  materialization by `Ontology.labels_for` label sets, idempotent
  `assertion_id`-keyed relationship merge, same-source interval closure,
  non-destructive re-merge, `ENDPOINT_UNIDENTIFIED` rejection AC-10) and
  `retract`. Sole writer of ontology-typed nodes, relationships, and lookup
  rows (§15.2, DD-19). Batch transactions run through the driver's raw
  session to collect per-statement outcomes (write_batch aggregates only).
- `graph/queries.py`: parameterized Cypher templates; label and relation-type
  segments built only from ontology data, never source data (§5.6).
- 8 unit tests (partitioning, key guard, metadata map) plus 11 integration
  tests (AC-05, AC-06, AC-07 partial, AC-08, AC-09, AC-10) green.

## 2026-08-01 — WP-06 (Cost ledger and budget governor)

- `cost/ledger.py`: `write_entry` (`:CostLedgerEntry` per §5.8, MERGE on the
  unique ledger_id) and `read_period_spend` (period sum read from the graph,
  never process memory — C-07).
- `cost/governor.py`: `Governor` per §8.9 — `check`/`commit`/`remaining`;
  monthly metering reads the graph every call (cross-process spend visible),
  envelope metering is in-process and never draws on the monthly ceiling
  (AC-15); refusal at the soft-stop fraction of the ceiling (AC-14).
- 10 unit tests plus 6 integration tests green.

## 2026-08-01 — WP-05 (Archive store)

- `archive/store.py`: `ArchiveStore` per §8.4 — SHA-256 content addressing,
  gzip compression, two-level hex prefix directories, atomic write by
  temporary name and rename; `put` idempotent.
- 9 unit tests including cross-process hash stability (Doc 2 §12.1).

## 2026-08-01 — WP-04 (Graph driver, schema provisioning, temporal fragments)

- `graph/driver.py`: `GraphDriver` with read-access-mode sessions (§7.2),
  single-transaction `write_batch` with `GraphWriteError` wrapping (§11),
  `EXPLAIN` plan parsing into `PlanSummary`.
- `graph/schema.py`: idempotent `provision()` of all §5.3 constraints and
  indexes (AC-03) plus the ontology downgrade guard (AC-01). One DDL
  statement per transaction: Neo4j fails a transaction issuing many schema
  changes with "insanely frequent schema changes".
- `graph/temporal.py`: `as_of`, `as_believed`, `currently` composable
  fragments with matching parameter helpers (§5.7).
- Integration conftest starts a disposable `neo4j:2026.06-community`
  container; 2026.x requires the first-boot admin user to be `neo4j`, so the
  conftest creates the `limes` test user via `CREATE USER`.
- 4 unit tests plus 9 integration tests green.

## 2026-08-01 — WP-03 (Ontology artifact, schema, registry, validator)

- `ontology/ontology.yaml` with 17 entity types and 30 relations (verified
  17/30), validated against `ontology.schema.json` and self-validated per §5.1.
- `model.py` (`Ontology`, `labels_for`, `permits`, `serialize_for_prompt`),
  `registry.py` (`load_ontology`), `validator.py` (`validate_assertions`).
- 46 unit tests in `test_ontology.py`.

## 2026-08-01 — WP-02 (Configuration, types, errors, logging)

- `config.py` with one typed field per §4.2 key and `load_settings()` failing
  startup with a named key (AC-01); full `.env.example`.
- `types.py` with every §5.5 core type; `errors.py` with the full §11
  hierarchy; `logging_setup.py` with secret redaction.
- 30 unit tests across `test_config`, `test_types`, `test_errors`,
  `test_logging`.

## 2026-08-01 — WP-01 (Repository skeleton, tooling, check_docs.py)

- Established the directory tree from Technical Specification §2 with empty
  packages for every `src/limes/*` module and `tests/`.
- `pyproject.toml` with all dependencies from Technical Specification §3,
  ruff (line length 100) and mypy (strict) configuration.
- `uv.lock` generated and `uv sync` verified against `./venv/`.
- `tools/check_docs.py` specification consistency validator (C1–C7) passes
  against the v2.0.0 document set.
- `README.md` (includes the personal-artifact disclaimer, AC-35) and
  `AGENTS.md` confirmed present.
- `.gitignore` (existing) covers Python, Docker, Neo4j data, and `.env`.

## BE-51 — dedicated embedding workspace credential

Embedding calls require LIMES_EMBEDDING_OPENROUTER_API_KEY with no chat-key
fallback; embedding catalogue pricing is separate from chat pricing. Policy 404
errors report bounded guardrail metadata. Model pins and dimensions are unchanged.

## 2026-11-04 — BE-53

Remove the retired EUobserver feed. OSM gets a 180-second configurable read
timeout, ordered mirror retries with attempt logs, and bounded root subdivision
on exhausted 502/503/504/read timeouts. Existing cursors and locks remain compatible.
