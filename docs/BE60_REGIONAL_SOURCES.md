# BE-60 regional officeholder source qualification

Date: 2026-11-28. Branch: `codex/be-60-nrw-officeholders`.
This is local source qualification evidence, **not completed A1 or BE-60 acceptance**.
The approved [design](superpowers/specs/2026-11-28-be-60-nrw-officeholders-design.md)
requires current rosters for these institutions, retaining encountered source history.
The explicit 2020/2025 historical-roster requirement applies to municipalities;
no exhaustive regional backfill was added.

Exact public response bytes, URL, final URL, UTC retrieval time, format, length and
SHA-256 are recorded in `work/be60/regional/manifest.json`. That working directory
contains local qualification material; no right to publish all raw HTML is claimed.
No acquisition job, production ingestion, paid model call, registry or adapter was run.

## Transport bounds and evidence

Budget set before collection: at most 80 requests and 12 minutes; one in flight
per source, at least one second between starts, up to three independent hosts in
parallel, at most two attempts per transient URL with five-second backoff plus
jitter, and stop denied access. Actual direct HTTP: 68 logical requests, one
attempt each; 67 HTTP 200, one 404. Additional initial web discovery used four
queries in one batch; there were no web fetch retries. Collection ran
21:24:02–21:28:28 UTC. A direct urllib transport diagnostic obtained the cabinet
page after the parent's web transport had timed out; it was not another web retry.
The three-host usage-notice batch overlapped the serial cabinet-profile job,
so aggregate concurrency briefly reached four independent hosts, exceeding the
planned three-host bound; no same-source concurrency was introduced. No further
requests were made after collection. All retained raw hashes were recomputed
successfully. Public redirects were
recorded; runtime allowlists must validate redirects before following them.

## Source matrix

Keys below are proposed scoped identifiers for integration, not changes to `nw`
or existing source IDs. Regional associations have NRW institution channels,
not invented municipal AGS codes. HTML is source-specific; no OParl version has
been demonstrated for these sources.

| Proposed scoped key | Official discovery and selected fixture | Required mapping and observed availability | Reconciliation status |
|---|---|---|---|
| `nw:05:landesregierung` | `https://www.land.nrw/landeskabinett`, `/staatssekretaerinnen-und-staatssekretaere`, `/ministerien-und-vertretungen`; `land_*` | Current MP, twelve minister roles, parliamentary secretary, fourteen civil secretary profiles; eleven ministries plus Staatskanzlei/minister for federal affairs | Actual named cards and 28 linked profiles captured; independent serving-roster count not established |
| `nw:059:bezirksregierung` | `https://www.bra.nrw.de/` → `/bezirksregierung/behoerdenleitung/der-regierungspraesident`; `br_arnsberg_leader` | Heinrich Böckelühr, Regierungspräsident; 2022-09-01 explicit start | One required RP role observed; no independent second roster |
| `nw:057:bezirksregierung` | `https://www.bezreg-detmold.nrw.de/` → `/wir-ueber-uns/regierungspraesidentin-anna-katharina-boelling`; `br_detmold_leader` | Anna Katharina Bölling, Regierungspräsidentin; individual start unknown on selected page | One required RP role observed; no independent second roster |
| `nw:051:bezirksregierung` | `https://www.brd.nrw.de/` → `/Ueber-uns/Behoerdenleitung`; `br_duesseldorf_leadership` | Thomas Schürmann, Regierungspräsident; source says since 2022, year precision only | One required RP role observed; exclude assistants/vizepräsidentin from this required channel |
| `nw:053:bezirksregierung` | `https://www.bezreg-koeln.nrw.de/` → `/behoerde-und-gremien/behoerdenleitung/regierungspraesident`; `br_koeln_leader` | Gregor Lange, Regierungspräsident; since March 2026, month precision | One required RP role observed; do not use former incumbent from stale snippets |
| `nw:055:bezirksregierung` | `https://www.bezreg-muenster.de/` redirects to `https://www.brms.nrw.de/` → `/bezirksregierung/behoerdenleitung/regierungspraesident`; `br_muenster_leader` | Andreas Bothe, Regierungspräsident; since September 2022, month precision | One required RP role observed; no independent second roster |
| `nw:05:rvr:executive` | `https://www.rvr.ruhr/politik-regionalverband/ueber-uns/start-organisation/`; `rvr_organisation` | Garrelt Duin, Regionaldirektor; date unknown on selected page | Current named office observed |
| `nw:05:rvr:versammlung` | RVR `/politik-regionalverband/ruhrparlament/` expressly links `https://ruhrparlament.de/committee?id=VV`; selected `/api.php?json=true&id=committees&action=get&committee_id=VV`; `rvr_members_json` | JSON current Verbandsversammlung body `VV`, parent `RVR`; 102 distinct person IDs: 91 voting members, 11 non-voting participants | Independent official overview says 91 seats; voting/countable membership channel matches 91; individual service dates and term identity absent from JSON |
| `nw:05:lvr:executive` | `https://www.lvr.de/lvr/ueber-uns/organisation/so-sind-wir-organisiert/`; `lvr_organisation` | Director Reiner Limbach; Landesrat/Dezernat channels 1–9 explicitly listed; Marc Janich both personnel and acting digital lead | Ten role channels, nine distinct current people; acting digital vacancy must not be represented as a newly elected Landesrat |
| `nw:05:lvr:versammlung` | Official LVR overview → `https://lavema.lvr.de/personen`; `/gremien/Gremien/` provides selected Landschaftsversammlung link, exact opaque query in manifest `lvr_assembly_members` | 16th term labelled 2025–2030 in official overview; actual assembly table contains 139 named rows with person links and roles | **Unreconciled:** metadata/overview 140, actual rows 139; VWG/BSW overview 5 versus 4 rows |
| `nw:05:lwl:executive` | `https://www2.lwl.org/de/LWL/portal/der-lwl-im-ueberblick/organisationsstruktur/`; `lwl_organisation`, `lwl_finance` | Dr. Georg Lunemann director since 2022-07-01; eight named Landesrat/dezernent channels; Patrick Bürger Erster Landesrat/Kämmerer since 2026-09-01 | Explicit eight-department universe observed; no independent current exact roster reconciliation |
| `nw:05:lwl:versammlung` | `https://www.politik.lwl.org/de/` links member disclosure page and `https://allris.lwl.org/public/gr020?GRLFDNR=1`; `lwl_members_disclosure`, `lwl_assembly` | Actual official disclosure page has 115 named headings; assembly overview says 114 and explicitly 16th term **2026–2030** | **Unreconciled:** 115 versus 114; ALLRIS returns Anubis proof-of-work challenge with HTTP 200 and was stopped; no successful roster claim |

RVR endpoint selection is evidenced, not guessed: `rvr_members` is a 518-byte
SPA shell; its published `rvr_bundle` links `Committee-CqrINsuv.js`, archived as
`rvr_committee_bundle`, whose request specifies `id=committees`, `action=get`,
`committee_id` from query `VV`. Its shared transport specifies `/api.php` and
`json=true`. No private API or authentication was used. Its nested `risUrl`
values point to another hostname; those hosts were **not** fetched or qualified.

## Parsing and allowed traversal

- Landesregierung: allow only `www.land.nrw` and the exact three listing paths,
  linked `/landeskabinett/`, `/staatssekretaerinnen-und-staatssekretaere/`, and
  `/ministerpraesident/hendrik-wuest` profile paths. `main .content-teaser`
  supplies cards; use profile `main h1` and actual introductory paragraphs for
  full role/date text. Exclude photo galleries, news recommendations and images.
  The secretary listing includes government spokesman Christian Wiermer: the
  listing alone does not establish he is a Staatssekretär. Josef Hovenjürgen is
  parliamentary secretary on the cabinet page, not a fifteenth civil secretary.
- RP pages: exact final host/path in the matrix only; parse `main` heading and
  named incumbent section. Do not turn staff contact blocks, private biography,
  outside memberships or email/phone fields into acquired roster entities.
- RVR: allow exact `www.rvr.ruhr` discovery paths and `ruhrparlament.de` public
  body `VV` request only. Parse `factions[].members[]`, preserve `id`, `pivot`
  role, voting permission and membership-countable flag. Faction is not party
  membership. Non-voting participants remain a distinct channel. No pagination
  is present in this demonstrated single-body response; no agendas or papers.
- LVR: allow exact public organisation/assembly overview and `lavema.lvr.de`
  `/gremien/` links selected from the qualified listing, scoped to the
  Landschaftsversammlung. Opaque `__` query strings are public navigation IDs,
  not stable person identifiers proved by this investigation. The selected
  `#table_mitglieder` has malformed tbody boundaries: only the first 47 rows are
  under tbody in HTML-parser output, while all table descendant rows supply139.
  Do not mistakenly treat `tbody tr` as the whole roster. Group headings carry
  published row counts. `/personen` initially returns only a filter form;
  GET form parameters also did not return the roster. Do not count those as data.
- LWL: allow `www2.lwl.org` exact organisation and finance profile paths and
  `www.politik.lwl.org` exact assembly/member disclosure paths. The disclosure
  names are `main h2.text`, not all headings or only linked PDFs: 115 names,
  only48 canonical PDF links. Do not collect financial disclosures to acquire
  roster names. One linked PDF was fetched as an example before its content
  type was known; its bytes were removed as unnecessary, retaining URL/hash
  and an explicit exclusion in the manifest. No challenge-solving, identity
  rotation or alternate access to denied ALLRIS was attempted.

No source is complete merely because a response was HTTP 200. Missing dates
remain unknown; date precision remains year/month/day as published. Term dates
do not supply individual appointment dates. Current cabinet pages expressly
include older service starts, which must survive normalization. Names alone
must not produce cross-provider person merges. `land_profile_mapping.json`,
`lvr_observed_members.json` and `lwl_observed_members.json` are derived inspection
artifacts, not reviewed identity matches or production datasets.

## Access and usage rules

Public unauthenticated access was demonstrated for retained pages; no published
rate quota was established. Continue the approved one-second-per-source rule
and bounded retries, independently of absent quota notices. `robots.txt` and
licence approval were not established by this run; absence of observed limits
is not an unrestricted reuse licence.

Captured notices: `land_usage` reserves general content and third-party rights,
permits evaluating/reprinting press releases and speeches with year/Land NRW
attribution, and requires contacting the editor for other non-journalistic
reuse; the selected rosters are not all press releases. `lvr_usage` reserves
texts/data and requires written permission for reproduction in other media.
`rvr_usage` restricts reuse of protected content beyond its information portal
without consent. `lwl_usage_current` requires contact for protected reuse not
otherwise legally allowed. Arnsberg reserves texts/data; Detmold notes
third-party rights. These are recorded notice contents, not a legal determination
about extracting public facts. Raw HTML/JS fixtures are local evidence and must
not be treated as licensed publication assets. Further usage clearance is
unverified. Düsseldorf/Köln/Münster individual notices were not inspected.

## Open qualification obligations

A1 remains incomplete: resolve LVR139/140 and LWL115/114 without inventing rows,
prove scoped stable membership identities and date semantics where absent,
record independent reconciliation as unverified where evidence is absent, and
resolve raw-fixture redistribution permission before publishing raw site assets.
The LWL ALLRIS challenge is a precise blocked transport, not proof that all
LWL official information is unavailable. Both alternative public pages remain
useful evidence but do not eliminate their observed count discrepancy.

## Offline parser diagnosis (2026-11-28)

`work/be60/regional/parser-mapping.json` now records proposed selectors,
explicit profile-to-ministry mappings, source identity limitations and observed
service starts. No additional network requests were made for this diagnosis.

The LVR discrepancy is substantive in the captured source: 139 distinct person
links and 139 actual member rows, grouped 47/31/23/20/7/5/**4**/2. Its own roster
metadata says 140 and the separate overview says VWG/BSW **5**. There is no
captured next-page link, duplicate person link, staff row or ended-membership
label explaining the discrepancy. It cannot be resolved by replacing the actual
row count with a legal seat total or the advertised count. Select all descendant
`#table_mitglieder tr` containing `td.column-gesamteBezeichnung`, rather than
`tbody tr`, because malformed tbody placement otherwise omits92 real rows.

The LWL disclosure page has 115 distinct names in115 uniform member cards.
There are no duplicate names or explicit staff/ended-service labels that justify
excluding a card. Forty-eight cards link to disclosures and67 do not: restricting
to linked cards would silently lose members and would still not establish stable
person identifiers. The separate assembly page explicitly reports114 members.
A stale disclosure entry or recent roster change is possible but unproved; no
specific person may be removed on this evidence.

The28 captured state profiles comprise MP, twelve minister roles, parliamentary
secretary Hovenjürgen and fourteen civil secretary profiles. The listing also
contains government spokesman Wiermer, whose secretary status is not established
and whose profile was not acquired. Civil secretaries include Milz for Sport und
Ehrenamt and Schulte in Staatskanzlei, plus two distinct MWIKE secretaries. It is
incorrect to require exactly one secretary for every ministry or to mistake
Wiermer for a missing secretary.

Specific dates improve on the listing's month-only summaries: Milz2017-06-30;
Höller, Krebs, Haase and Türkeli-Dehnert2022-06-30; Schulte2022-06-29.
Günnewig, Lesmeister, Bahr, Heidmeier, Mauer, Sieveke, Brückner and Berges remain
June2022 precision on captured evidence. Schulte additionally took the federal
affairs/media secretary role in June2025, with day unknown. Neubaur explicitly
holds both minister and deputy Ministerpräsident roles from2022-06-29. Wüst's
first service2021-10-27 and re-election/sworn-in event2022-06-28 are separate
source facts; do not invent a service gap between them.

Institution IDs need explicit reviewed scoped mappings. The source identifies
eleven ministries plus Staatskanzlei; Liminski's federal/european affairs minister
role and Chef der Staatskanzlei belong to Staatskanzlei, not an invented twelfth
independent ministry. An organisation page URL identifies its office/body and
may survive a successor: it must not become a permanent person ID. Land NRW
individual profile URLs are usable source-scoped person candidates, with rename
stability unproved. LVR's opaque person links, LWL name-only cards and absent
provider membership IDs leave durable person/episode identity qualification
open. Preserve secondary personal roles as separate office episodes and keep
institution parentage distinct from an inferred personal mandate in each parent.

## Pure parser implementation and local verification

`src/limes/public_offices/regional_parsing.py` exposes
`parse_regional_page(kind, payload, url, observed) -> Page` with kinds
`govt-directory`, `govt-profile`, `rp`, `rvr-json`, `lvr-directory`,
`lvr-assembly`, `lwl-directory`, and `lwl-disclosure`. It performs no network
requests. Transport still owns registered exact host/path validation and independent
reconciliation; a parsed Page does not assert a coherent complete snapshot.

Source person profile URLs/provider IDs remain distinct from derived
body/role/person episode IDs. Office-only URLs and disclosure cards produce
`observation:<raw-sha256>:<locator>` identities with
`identity_basis=source_observation` and explicit unresolved-identity status.
These must remain review-required partial coverage, including identical names in
multiple departments. Fraktion observations carry their actual assembly body;
no party membership is inferred. No contact/financial/biography fields are emitted.

The22 new constructed-format tests were run failing before their implementation
and regressions, then pass together with11 existing public-office tests:
`venv/bin/python -m pytest tests/unit/test_be60_regional.py tests/unit/test_public_offices.py -q`
→33 passed. Targeted Ruff and targeted mypy also pass. The parent owns the
single authoritative full-candidate run; this is affected-module verification,
not a full-package result.

An additional offline execution against40 actual previously captured pages is
recorded in `work/be60/regional/parser-results.json`: cabinet/secretary discovery
returns14+14 qualified profile links;28 profiles emit32 separate office rows
(including Neubaur deputy role, Liminski chief role and Schulte's three offices);
five RP pages each emit one named source-observation office, with source-supported
precision. RVR emits102 rows, preserving91 voting and11 non-voting channels;
LVR executive emits10 office observations; LWL executive emits nine; LVR assembly
emits139 with source expected140; LWL disclosure emits115 with expected count
unknown on that particular page. The independent LWL114 count remains separate
qualification evidence rather than an invented parser count. These outputs do
not resolve source discrepancies, persistent identity gaps or raw reuse clearance.
Individual service ends/unknown dates remain unknown. No exhaustive historical
regional episodes, term inference or automated cross-provider identity merge is
implemented by these parsers.

## Source-excerpt regressions (2026-11-29)

Offline continuation found that the LVR executive parser flattened the whole
teaser card, joining heading words to names (for example `Organisation Marc
Janich`). It now extracts names from the card paragraphs separately from the
heading. All ten observed names retain their source spelling; the same named
person in personnel and acting digital roles retains two unresolved observations.

New `rvr-directory` support reads the named Regionaldirektor from the official
organisation page's leadership caption. It emits one source observation with
unknown service dates; the photo filename/date is not an appointment date or
independent current-service verification. New `lwl-finance` support reads the
explicit dated service clause, retaining Erster Landesrat, Kämmerer and finance
Dezernent as separate observations from 2026-09-01. Repeated desktop/mobile
clauses must agree. Contacts and private biography are not emitted.

Bounded source text excerpts and original/fixture hashes, source URLs and capture
times are recorded in `tests/fixtures/public_offices/be60_regional/manifest.json`.
These are transformed heading/paragraph/caption regression excerpts, not complete
site assets; full raw-site publication clearance remains unverified. The three
regressions were observed failing before fixes; affected regional and legacy
public-office tests then passed **37 tests**. Targeted Ruff and mypy pass.
Offline execution against the three original captures also returned the corrected
ten LVR names, one RVR executive observation and three LWL finance office
observations. No source was fetched, registered, ingested or declared complete.

Acquisition must still qualify/check the ministries mapping, stable episode
identities and per-channel completeness. State government discovery/profile joins
must use membership IDs, not person IDs, because profiles emit several offices.
The LVR 139/140 and LWL 115/114 discrepancies and denied LWL ALLRIS transport
remain unchanged full-parent acceptance blockers. Unknown independent counts
remain unverified rather than invented. Per-source source-observation identities
must not be merged by equal names, including observations from the LWL directory
and its separate finance profile.

Missing stable person identifiers now remain solely in `identity_basis` and the
normalizer/resolver's review-required status, rather than also being stored as a
permanent source contradiction in `Member.conflicts`. Four regional identity
classification regressions failed before this correction and pass after it.
Actual source contradictions remain conflicts. This permits a later explicit
identity review to resolve identity uncertainty without hiding source conflicts;
existing archived snapshots remain readable by the wire model.

## Current regional acquisition mapping — 2026-11-29

The durable [structured regional catalogue](BE60_REGIONAL_CATALOGUE.json) now
records all twelve required regional channels and 51 exact observed endpoint
mappings, including URL/origin/path/query, parser purpose, original response hash,
retrieval time, role, count and identity caveats. This is qualification evidence
for implementation, not registered runtime configuration or successful acquisition.
Only current regional rosters are required; preserve encountered dated history,
without adding exhaustive regional backfill.

The approved design explicitly permits unavailable independent counts to remain
unverified; D-114 permits source-observation identities pending review. Therefore
those conditions, and an openly represented source count disagreement, do not
make a publicly demonstrated format unavailable or prevent implementing partial,
fail-closed acquisition. They prevent claiming reconciled serving-roster coverage.
The earlier statement that regional count reconciliation itself blocks all A1
source-format qualification is superseded by this distinction. All twelve required
regional channels have demonstrated public alternatives; complete BE-60 A1 still
requires municipal/Kreis qualification and integrated fixture checks. No missing
person, date, identity or successful coverage may be invented to close it.

### LVR: identify the missing named member, preserve disagreement

The official `lavema.lvr.de/fraktionen` listing links the VWG/BSW detail page
whose exact opaque query is in the structured catalogue. Its `#table0` has five
assembly-person rows followed by nine `sachkundige*r Bürger*in` rows. The five are
Henning Rehse, Peter Horster, Andreas Danne, **Kai Hemsteeg** and Beate Plötner.
The first two carry faction leadership roles, the next three explicitly carry
`Mitglied der Landschaftsversammlung`. Only Hemsteeg is absent from the captured
139-member assembly list. His linked public person page independently has the
same explicit assembly role heading and says displayed relationships are current.

A fresh recheck of the main assembly page still yields 139 and no Hemsteeg. Thus
a **named composite of 140** is supported by the official assembly and faction
pages, consistent with the published total; the original main-page disagreement
remains evidence and must stay visible. Acquisition must join the additional
explicit assembly member by exact provider person URL, distinguish the faction
leadership office from the assembly office, exclude the nine expert rows and
recheck the participating pages. No automatic coverage upgrade follows from this
qualification. The new `lvr-faction-assembly` catalogue label is an implementation
mapping, not an assertion that such a parser is already shipped.

The person page's `17.11.2026` occurs in the **Stadt Essen membership-corporation
relationship**, not an explicitly dated assembly appointment. Do not use it as an
assembly service start. Bounded role/table excerpts and original/fixture hashes
are retained in `tests/fixtures/public_offices/be60_regional/manifest.json`;
personal/contact/disclosure content is excluded. The full newly fetched person
profile was discarded after hashing rather than retained as a contact dataset.

### LWL: qualify the public alternative with conflicting coverage

The official assembly page links the public member disclosure heading list.
Its 115 names qualify a source-observation roster; acquiring the names does not
require downloading financial PDFs or resolving the challenged ALLRIS route.
The same official site's seat-distribution page independently publishes 114,
with distribution 39 + 28 + 18 + 14 + 8 + 6 + 1. Its faction overview repeats
that distribution with explicit `Stand: 22.01.2026`. Neither identifies a named
resignation or explains which disclosure card differs. Retain all 115 observations
and the 114-versus-115 contradiction; no specific person may be removed or declared
non-serving. `lwl-disclosure` parsing already supports these headings. Identities
remain unresolved observations, and serving-roster coverage remains conflicted.

The official assembly page's linked `/de/landschaftsversammlung/wahlen-und-statistiken/`
returns 404; no retry or guessed replacement was attempted. The previously
challenged `allris.lwl.org` host was not accessed. No alternate host, identity or
challenge solver was used. This is a supported partial public alternative,
not a claim that the denied path became available.

### Continuation access and verification evidence

This continuation made eight logical public requests, one transport attempt each:
seven HTTP 200 and one HTTP 404; there were no automatic/manual retries. Same-source
starts were spaced by at least one second and requests ran serially. Original
successful response metadata is in ignored
`work/be60/regional-continuation/manifest.json`; the 404 returned before that script
could append a manifest row and is recorded here, not invented as captured bytes.
No production acquisition, registry modification, ingestion, paid call or publication
was performed. No raw site asset publication permission is asserted.
