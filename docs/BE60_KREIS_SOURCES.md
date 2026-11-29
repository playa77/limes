# BE-60 Kreis source qualification evidence

Date: 2026-11-28. Status: **partial qualification; A1 blocked**. All31 required jurisdictions are represented. No adapter is approved by this document. Canonical identifiers must come from `limes.geo_scope`, not the research slugs below.

## Evidence and access

Phase1:90 logical public GET requests. Targeted phase2:55 additional logical requests, including6 read-only public historical-form POSTs. One attempt each, no retries; no paid calls or ingestion. Requests started at21:24 UTC. At most8 independent official domains concurrently; provider requests paced at least1.1seconds after completion. Two ratsinfomanagement host requests were inadvertently dispatched independently; both denied403, no retries or further provider access. Public HTML bytes and JSON response bytes (retained with `.html` suffix) are in `work/be60/kreise/`; sibling `.json` records contain requested/final URL, UTC retrieval time, status, content type, SHA-256 and selected public links. SHA-256 is over exact response bytes. Each response was bounded at3MB; no bound was reached. Redirects were handled by urllib; logical count excludes redirect hops. No cookie login, credentials, private portal or meeting/paper traversal.

No blanket reuse licence, robots policy or published rate quota was established. Public unauthenticated access is observed access evidence only. Runtime use requires source-specific access/usage qualification; do not infer a licence from OParl. Expected membership counts and independent reconciliation remain unverified unless explicitly stated, and stated legal/electoral counts do not prove current service.

## Per-jurisdiction matrix

For every normal Kreis map `Landrat/Landrätin` to executive office and `Kreistagsmitglied/Kreistagsabgeordnete(r)` to council mandate at its own Kreistag. For Aachen preserve the actual source roles: **Städteregionsrat/Städteregionsrätin** is the Landrat-equivalent executive, **Städteregionstag** the Kreistag-equivalent body, and **Städteregionstagsmitglied** a mandate; do not confuse its chair/deputy roles with the executive role. Fraktion is never evidence of party membership. Dates displayed for individual membership remain individual dates, not whole-term dates.

| Research key / required institution | Official discovery | Exact observed response / format | Term and completeness evidence / blocker |
|---|---|---|---|
| `aachen` — Städteregion Aachen | [official](https://www.staedteregion-aachen.de/) | [aachen-roster](https://gremieninfo.staedteregion-aachen.de/public/gr020?GRLFDNR=26) / HTML; fixture `aachen-roster` | Current full HTML member table with individual start dates; date-selection POST form exists. 2020 response untested.  |
| `borken` — Kreis Borken | [official](https://www.kreis-borken.de/) | [borken-portal](https://secure.kreis-borken.de/BI/info.asp) / HTML; fixture `borken-portal` | Official page embeds secure.kreis-borken.de/BI/info.asp; SessionNet landing only.  |
| `coesfeld` — Kreis Coesfeld | [official](https://www.kreis-coesfeld.de/) | [coesfeld-members](https://kreistagsinfo.kreis-coesfeld.de/bi/kp0040.asp?__kgrnr=1&) / HTML; fixture `coesfeld-members` | Official member link captured, SessionNet member table; historical term selection untested.  |
| `dueren` — Kreis Düren | [official](https://www.kreis-dueren.de/) | [dueren-landrat](https://www.kreis-dueren.de/kacheln/behoerdenleitung) / HTML; fixture `dueren-landrat` | Executive page proves Dr. Ralf Nolten in office since 2025-11-01; Kreistag source not yet located.  |
| `ennepe-ruhr` — Ennepe-Ruhr-Kreis | [official](https://www.enkreis.de/) | [ennepe-ruhr-roster](https://www.enkreis.de/politik-verwaltung/politik/kreistagsinformationssystem) / HTML; fixture `ennepe-ruhr-roster` | Officially linked SessionNet portal captured; membership and historical terms not yet qualified.  |
| `euskirchen` — Kreis Euskirchen | [official](https://www.kreis-euskirchen.de/) | [euskirchen-kreistag](https://www.kreis-euskirchen.de/themen/politik-verwaltung/kreistag/) / HTML; fixture `euskirchen-kreistag` | Official Kreistag page captured. Discovery OParl rim4520 self-identifies Kreis but official exact association unproven; legislativeTermList returns empty array.  |
| `guetersloh` — Kreis Gütersloh | [official](https://www.kreis-guetersloh.de/) | [guetersloh-roster](https://ratsinfo.kreis-guetersloh.de/startseite) / HTML; fixture `guetersloh-roster` | Official homepage links current ratsinfo portal; OParl rim4890 self-identifies Kreis but exact official association unproven; legislativeTermList empty array.  |
| `heinsberg` — Kreis Heinsberg | [official](https://www.kreis-heinsberg.de/) | [heinsberg-roster](https://www.kreis-heinsberg.de/politik.html) / HTML; fixture `heinsberg-roster` | Official Kreistag page states 58 members for2025–2030 and links owl-it SessionNet; member list not captured.  |
| `herford` — Kreis Herford | [official](https://www.kreis-herford.de/) | [herford-roster](https://www.kreis-herford.de/redirect.phtml?extlink=1&La=1&url_fid=2807.338.1) / HTTP Error 403: Forbidden; fixture `herford-roster` | Official redirect returned403; denied path not retried.  |
| `hochsauerland` — Hochsauerlandkreis | [official](https://www.hochsauerlandkreis.de/) | [hochsauerland-portal](https://hochsauerlandkreis.ratsinfomanagement.net/) / HTTP Error 403: Forbidden; fixture `hochsauerland-portal` | Officially linked ratsinfomanagement portal returned403.  |
| `hoexter` — Kreis Höxter | [official](https://www.kreis-hoexter.de/) | [hoexter-portal](https://kreis-hoexter.gremien.info/) / HTML; fixture `hoexter-portal` | Officially linked portal returns518-byte JS application shell, not roster.  |
| `kleve` — Kreis Kleve | [official](https://www.kreis-kleve.de/) | [kleve-roster](https://www.kreis-kleve.de/kreis-kleve/politik-und-kreistag/kreistagsinformationssystem) / HTML; fixture `kleve-roster` | Official navigation links kis.kreis-kleve.de; roster not captured.  |
| `lippe` — Kreis Lippe | [official](https://www.kreis-lippe.de/) | [lippe-roster](https://www.kreis-lippe.de/kreis-lippe/politik/kreistagsinfoportal.php) / HTML; fixture `lippe-roster` | Official page iframe names sessionnet.owl-it.de/kreis_lippe/bi/info.asp; roster not captured.  |
| `maerkischer` — Märkischer Kreis | [official](https://www.maerkischer-kreis.de/) | [maerkischer-members](https://www.maerkischer-kreis.sitzung-online.de/public/gr020?GRLFDNR=12076) / HTML; fixture `maerkischer-members` | Full ALLRIS current member table with person-specific starts, including pre2025 and later replacements. Historical selector present but2020 response untested.  |
| `mettmann` — Kreis Mettmann | [official](https://www.kreis-mettmann.de/) | [mettmann-roster](https://www.kreis-mettmann.de/Kreis-Politik/Kreistag/) / HTML; fixture `mettmann-roster` | Official page links separate Kreistagsmitglieder and information system pages; member content not fetched.  |
| `minden-luebbecke` — Kreis Minden-Lübbecke | [official](https://www.minden-luebbecke.de/) | [minden-luebbecke-portal](https://minden-luebbecke.ratsinfomanagement.net/) / HTTP Error 403: Forbidden; fixture `minden-luebbecke-portal` | Officially linked ratsinfomanagement portal returned403.  |
| `oberbergischer` — Oberbergischer Kreis | [official](https://www.obk.de/) | [oberbergischer-portal](https://sessionnet.owl-it.de/obk/BI/info.asp) / HTML; fixture `oberbergischer-portal` | Officially linked SessionNet calendar HTML only; member list not captured.  |
| `olpe` — Kreis Olpe | [official](https://www.kreis-olpe.de/) | [olpe-roster](https://gremien.kreis-olpe.de/) / HTML; fixture `olpe-roster` | Official redirect resolves gremien.kreis-olpe.de, current portal; roster not captured.  |
| `paderborn` — Kreis Paderborn | [official](https://www.kreis-paderborn.de/) | [paderborn-portal](https://sessionnet.owl-it.de/kreis_paderborn/bi/) / HTML; fixture `paderborn-portal` | Officially linked portal returns641-byte meta refresh to default.asp; roster not captured.  |
| `recklinghausen` — Kreis Recklinghausen | [official](https://www.kreis-re.de/) | [recklinghausen-portal](https://kvrecklinghausen.gremien.info/) / HTML; fixture `recklinghausen-portal` | Official politics page links kvrecklinghausen.gremien.info;518-byte JS shell only.  |
| `rhein-erft` — Rhein-Erft-Kreis | [official](https://www.rhein-erft-kreis.de/) | [rhein-erft-kreistag](https://www.rhein-erft-kreis.de/verwaltung/kreistag.php) / HTML; fixture `rhein-erft-kreistag` | Official Kreistag page links sitzungsdienst-und-sitzungsunterlagen.php; page states84 current members, roster not captured.  |
| `rhein-kreis-neuss` — Rhein-Kreis Neuss | [official](https://www.rhein-kreis-neuss.de/) | [neuss-politik](https://www.rhein-kreis-neuss.de/de/verwaltung-politik/politik-wahlen/) / HTML; fixture `neuss-politik` | Official politics page links session.rhein-kreis-neuss.de/bi/; current executive official page captured; roster not captured.  |
| `rhein-sieg` — Rhein-Sieg-Kreis | [official](https://www.rhein-sieg-kreis.de/) | [rhein-sieg-portal](https://sessionnet.owl-it.de/rhein-sieg-kreis/BI/) / HTML; fixture `rhein-sieg-portal` | Official page links owl-it/rhein-sieg-kreis/BI;641-byte meta refresh shell only.  |
| `rheinisch-bergischer` — Rheinisch-Bergischer Kreis | [official](https://www.rbk-direkt.de/) | [rheinisch-bergischer-roster](https://rbk4.rbkdv.de/) / HTML; fixture `rheinisch-bergischer-roster` | Official homepage links rbk4.rbkdv.de; current portal plus official member links, roster not captured.  |
| `siegen-wittgenstein` — Kreis Siegen-Wittgenstein | [official](https://www.siegen-wittgenstein.de/) | [siegen-wittgenstein-roster](https://gremien.siegen-wittgenstein.de/) / HTML; fixture `siegen-wittgenstein-roster` | Official homepage links gremien.siegen-wittgenstein.de; current portal captured, roster not captured.  |
| `soest` — Kreis Soest | [official](https://www.kreis-soest.de/) | [soest-roster](https://www.kreis-soest.sitzung-online.de/public/) / HTML; fixture `soest-roster` | Official homepage links sitzung-online; body search defaults to only currently active; exact member body ID unresolved.  |
| `steinfurt` — Kreis Steinfurt | [official](https://www.kreis-steinfurt.de/) | [steinfurt-roster](https://www.kreis-steinfurt.de/kv_steinfurt/Politik/Kreistag/Fraktionen%20und%20Kreistagsabgeordnete/) / HTML; fixture `steinfurt-roster` | Official Fraktionen und Kreistagsabgeordnete page captured;2020 history not proved.  |
| `unna` — Kreis Unna | [official](https://www.kreis-unna.de/) | [unna-roster](https://www.kreis-unna.de/Gesellschaft/Politik/Kreistag/) / HTML; fixture `unna-roster` | Official Kreistag page links official Gremien-Informationsportal redirect and Kreistagsmitglieder document collection; targets not fetched.  |
| `viersen` — Kreis Viersen | [official](https://www.kreis-viersen.de/) | [viersen-body](https://kis.kreis-viersen.de/webservice/oparl/v1.0/body) / OParl1.0 JSON; fixture `viersen-body` | Official homepage links kis host; OParl1.0 Body includes2020–2025 term but no2025–2030 term. Organization page1/5 contains dated old/current groups, numerous reference-only objects; roster completeness unproved.  |
| `warendorf` — Kreis Warendorf | [official](https://www.kreis-warendorf.de/) | [warendorf-roster](https://www.kreis-warendorf.de/w1/sessionnet/bi/kp0040.php?__kgrnr=11&) / HTML; fixture `warendorf-roster` | Official homepage member link returns SessionNet table,79 rows incl ended episodes; full2020 roster not proved.  |
| `wesel` — Kreis Wesel | [official](https://www.kreis-wesel.de/) | [wesel-roster](https://kis.kreis-wesel.de/) / HTML; fixture `wesel-roster` | Official homepage links kis.kreis-wesel.de; current portal captured, roster not captured.  |

## Cross-cutting qualification blockers

- Independent reconciliation remains outstanding for every Kreis, including the newly captured historical rosters below. A current roster with old entry dates is insufficient historical membership coverage.

- Aachen and Märkischer ALLRIS expose POST date selectors (`panelHeading:dateTextField`) with per-page tokens. Tokens are transient page mechanics. Targeted phase2 successfully submitted those actual public date-selection forms; see the follow-up below.

- Viersen OParl body URL: `https://kis.kreis-viersen.de/webservice/oparl/v1.0/body/1`. Embedded term `1851` spans2020-11-01 through2025-10-31. Missing2025 term is an observed API omission, not proof that no official2025 source exists. Organization collection reports124 elements,25/page,5pages; only first page qualified, so no truncation may be called complete.

- Gütersloh1.1 body `https://sdnetrim.kdvz-frechen.de/rim4890/webservice/oparl/v1.1/body/1`; Euskirchen1.1 body `https://sdnetrim.kdvz-frechen.de/rim4520/webservice/oparl/v1.1/body/1`. Each body collection has1element/1page and links separate person, organization, membership and legislativeTermList resources. Both term resources returned `[]`. Self-identification plus third-party discovery does not establish exact official association.

- Allowed host/path rules are not yet a production allowlist. Officially associated portal hosts above supply discovery evidence only; qualify exact roster paths and their cross-references before traversal. Exclude personal/gi/ri logins, mail/phone fields, meetings, papers, agendas and unrelated organisation types.

- JS shells, meta refresh,403 and missing body IDs are precise format/access gaps; none warrants guessed endpoints, blank rosters, silently disabled sources or successful coverage.

## Integrity inventory

`manifest.json` lists every logical request and hash. It is research evidence, not a product source registry. Raw public captures remain under ignored `work/`; copy only bounded necessary parser fixtures into tracked tests once their format/authority is fully qualified.

## Targeted historical follow-up — supersedes earlier unfetched assessments

The additional phase follows actual published links and public read-only form actions. It does not retry denied sources. HTTP redirects are still excluded from the logical-request count. ALLRIS requests used a dedicated cookie jar for each public site, a fresh page, its actual form action and hidden field names, and the existing `panelHeading:dateTextField` input. Only the requested date and public display button were submitted; no private methods were used. Public page tokens are transient mechanics, omitted from metadata. Raw public response bytes remain exact.

| Jurisdiction | Actual historical source and captured result | Feasibility and remaining evidence |
|---|---|---|
| Städteregion Aachen | Officially linked `/public/gr020?GRLFDNR=26`; public POST at2020-12-01 yields73members,2025-12-01 yields75members. Fixtures `aachen-history-2020-12-01` and `aachen-history-2025-12-01`. Current original observation75. | Both dated serving rosters **available**, with individual service dates. A selected-day snapshot does not establish every replacement throughout an entire term. `Heute und früher` request retained current count; comprehensive episode semantics need further qualification. |
| Märkischer Kreis | Officially linked `/public/gr020?GRLFDNR=12076`; corresponding dated POSTs yield77members at2020-12-01 and87at2025-12-01. Fixtures `maerkischer-history-*`. | Both dated serving rosters **available**; full-term episode completeness independently unverified. Preserve genuine pre2020 service starts. |
| Kreis Warendorf | Official SessionNet real2020link `kp0040.php?__cwpnr=7&__cselect=0&__kgrnr=11` yields85rows;2025link `__cwpnr=8` yields79rows. Fixtures `warendorf-roster-follow0` and `warendorf-roster-follow1`. | Both full rendered term roster lists **available**, including entered/ended rows and dated replacements. Counts are source row counts, not distinct-person or independently verified mandate counts. Source dates contain coincident starts/ends around constituting meetings; preserve source values and qualify interpretation. |
| Kreis Coesfeld | Official member page links `kp0040.asp?__cwpnr=6&__cselect=0&__kgrnr=1` for10.Wahlperiode (2020) and `__cwpnr=8` for11.Wahlperiode(2025). Fixtures `coesfeld-members-follow2`:69rows and `coesfeld-members-follow1`:83rows. | Both full rendered term lists **available**, with individual entry/exit dates, ended rows, later replacements and executive/deputy roles. Role/episode reconciliation still required; never treat every row as an elected councillor. |
| Kreis Borken | Official secure.kreis-borken.de SessionNet body `__kgrnr=1`,2020term `__cwpnr=12` yields68rows and2025term `__cwpnr=13` yields66rows. Fixtures `borken-portal-follow0-follow0-qualified1` and `...qualified0`. | Both rendered serving term lists **available**, including ended rows. Independent completeness reconciliation remains open. |
| Oberbergischer Kreis | Official owl-it SessionNet member body `__kgrnr=63`,2020term `__cwpnr=10`:77rows;2025term `__cwpnr=11`:78rows. Fixtures `oberbergischer-portal-follow0-follow0-target1` and `...-qualified0`. | Both rendered full term lists **available**, including individual source dates and ended rows. Independent count and role reconciliation remains open. |
| Kreis Lippe | Official iframe links owl-it SessionNet body `__kgrnr=103`. Current2025term rendered list74rows in `lippe-public-target0-qualified0`. The same page exposes actual2020term `__cwpnr=5`. | Historical link is public and followed in `lippe-public-target0-qualified0-2020`; its rendered historical list contains49source rows. Completeness still requires independent role/episode reconciliation. |
| Kreis Wesel | Official portal real Kreistag member target returns full grouped member table in `wesel-gremien-target0`, including individual roles and Fraktion headings. | Current member roster **available**. Historical selection not yet qualified; do not call2020unavailable. |
| Ennepe-Ruhr-Kreis | Official owl-it SessionNet member body `__kgrnr=1` returns63rows in `ennepe-ruhr-portal-follow0-follow0`. | Current member list **available**. Term control/history not yet qualified; do not claim unavailable. |

Several SD.NET navigation links are stateful: following a captured Kreistag link from a new HTTP session sometimes returns the start page, so a200response is not roster success. Kreis Kleve's actual Kreistag target returned member content, while Gütersloh/Viersen/Siegen navigation attempts returned start pages. Their historical feasibility remains **not qualified**, not unavailable. The Olpe captured Kreistag navigation target failed DNS; this is not evidence that the official public portal as a whole is unavailable.

Euskirchen's official `Kreistagsinformationssystem` article explicitly links `https://sdnet.kreis-euskirchen.de/`. This establishes the current official frontend association; it does not by itself prove the older rim4520OParl URL. Neuss, Paderborn and Rhein-Sieg publish two-stage public meta refreshes; exact targets were followed rather than fabricated.

These results materially improve feasibility: historical serving-roster access demonstrably exists in multiple shared HTML formats. They do not establish all31Kreise coverage or independently reconciled acceptance. The remaining jurisdictions have **unfetched/unqualified roster paths**, not demonstrated historical nonavailability, except the narrowly denied provider paths documented above. A1 remains blocked on their qualification and independent reconciliation.

## Pure municipal HTML parser evidence

`src/limes/public_offices/council_parsing.py` implements only qualified ALLRIS member tables and SessionNet member rows, without acquisition or registration. `parse_council_page` requires caller-qualified body identity/name, with optional qualified term, roster view date and explicit parent council for faction placement. `discover_council_links` returns only actual same-host public body/term links, excluding meetings, papers, logins and private paths. The transport must still enforce its qualified host/path allowlist.

A source-unlinked named row is retained with observation-scoped identity `observation:<raw SHA-256>:<DOM locator>`, `identity_basis=source_observation`, and an explicit identity-review conflict. It cannot establish a persistent person or cross-observation name merge. Missing names, malformed supplied person identifiers, malformed supplied dates and conflicting duplicate memberships fail visibly. Source dates remain unknown when absent; published inclusive end dates become exclusive UTC next-day boundaries. An ALLRIS historical view is historical even when retrieved today. Term labels and observation time never manufacture service dates. Faction context never populates party membership.

Manual parsing of the original qualification bytes produced the following row counts, independently compared with visible source table counts. These are parser preservation evidence, not independent reconciliation:

| Actual capture | Current episodes | Historical episodes | Observation-scoped identities |
|---|---:|---:|---:|
| Aachen current |75|0|0|
| Märkischer current |87|0|0|
| Aachen2020-12-01 |0|73|1|
| Märkischer2020-12-01 |0|77|1|
| Warendorf2020 |0|85|35|
| Warendorf2025 |66|13|9|
| Coesfeld2020 |0|69|25|
| Coesfeld2025 |59|24|16|
| Borken2020 |0|68|17|
| Oberbergischer2020 |0|77|18|
| Lippe2020 |0|49|0|

Two exact bounded original captures (Aachen2020 and Coesfeld2020) are retained under `tests/fixtures/public_offices/be60_council/`, with URL/time/hash provenance. Constructed protocol examples in the tests are explicitly labelled and are not original source captures. Published ALLRIS counts are preserved even when they conflict with parsed episodes; SessionNet independent expected counts remain unknown. Selected-day snapshots still do not prove every change throughout a term. No source registration or successful full-package coverage follows.

## Continuation — 2026-11-29

This continuation reused the original captures before accessing public sources.
Fourteen additional logical GETs succeeded with one transport attempt each and
no application retry. The first six invocations inside the restricted sandbox
failed DNS before any HTTP response; explicit network access then allowed the
six requests and eight actual linked roster/term requests. Those six local DNS
failures are additional attempts, not successful remote requests. Each response
was bounded at 3 MB, with a 25-second request timeout. One request was in flight;
starts on the shared `sessionnet.owl-it.de` provider were separated by at least
1.1 seconds. No denied/challenged path was retried. Redirect hops remain excluded
from the logical count. Evidence is `work/be60/kreise/follow3-*`; the two one-shot
qualification scripts are evidence helpers, not shipped acquisition code.

### Additional exact historical roster mappings

The official discovery chain was already captured: Paderborn and Rhein-Sieg
link their respective SessionNet portals. Their published `gr0040.asp` Gremien
pages link the named Kreistag, and its actual period menu supplies these URLs.
The complete rendered table, rather than an election result, was captured.

| Canonical Kreis | Qualified body/term | Exact roster URL | Preserved source rows / parser result |
|---|---|---|---|
| `05774` Kreis Paderborn | Kreistag, Wahlperiode 2020–2025 | `https://sessionnet.owl-it.de/kreis_paderborn/bi/kp0040.asp?__cwpnr=4&__cselect=0&__kgrnr=1` | 99 rows; 99 historical episodes |
| `05774` Kreis Paderborn | Kreistag, Wahlperiode 2025–2030 | `https://sessionnet.owl-it.de/kreis_paderborn/bi/kp0040.asp?__cwpnr=5&__cselect=0&__kgrnr=1` | 78 rows; 69 current, 9 ended episodes |
| `05382` Rhein-Sieg-Kreis | Kreistag, Wahlperiode 2020–2025 | `https://sessionnet.owl-it.de/rhein-sieg-kreis/BI/kp0040.asp?__cwpnr=8&__cselect=0&__kgrnr=116` | 140 rows; 140 historical episodes |
| `05382` Rhein-Sieg-Kreis | Kreistag, Wahlperiode 2025–2030 | `https://sessionnet.owl-it.de/rhein-sieg-kreis/BI/kp0040.asp?__cwpnr=9&__cselect=0&__kgrnr=116` | 90 rows; 90 current episodes |

All four exact response byte files are promoted to
`tests/fixtures/public_offices/be60_council/{paderborn,rhein-sieg}_{2020,2025}.html`.
`provenance.json` records requested/final URL, UTC retrieval time and SHA-256.
The existing pure parser was executed against all four captures, using the
source-labelled term and timezone-aware observation. It retained every table row
as an episode with the above current/historical split. These are row-preservation
checks, not independent mandate counts or full acquisition/replay acceptance.
Rows include roles such as Landrat and deputies; a raw row count is not the
number of elected councillors. The 2020 rosters are available; individual dates,
ended rows and missing identities still require the existing qualification rules.

Rhein-Kreis Neuss's published member link now resolves to a full SessionNet
roster at `https://session.rhein-kreis-neuss.de/bi/kp0040.asp?__kgrnr=1`.
Actual period links `__cwpnr=18` and `__cwpnr=17` return 79 and 44 member-table
rows. Their labels are **XVIII. Wahlperiode** and **XVII. Wahlperiode**;
calendar-year mapping is not established by those labels. They must not yet be
registered as 2025 and 2020 sources. This installation uses `td.pelink` for names,
where the currently fixture-qualified parser requires `td.pename`; returning
HTTP 200 does not establish parser support. The source's optional dates/ended-row
semantics and independent count also remain unqualified.

The official Heinsberg executive page
`https://www.kreis-heinsberg.de/verwaltung/landrat.html` names **Stephan Pusch**
and reports his re-election in September 2025. Election dates must not be used
as assumed service-entry dates. Steinfurt's actual official `Politik/Landrat/`
page names **Dr. Martin Sommer** and provides an explicit service-entry narrative;
this is executive evidence, not a historical council roster. Mettmann's actual
`Kreistagsmitglieder` page links its information system and a distinct
`Ehemalige-Kreistagsmitglieder` collection. Those targets remain unqualified;
no assumption that history is unavailable follows.

### Canonical jurisdiction and remaining channel register

The canonical codes below are read from `limes.geo_scope.nrw_kreise()` and are
county identifiers, never municipal AGS values. `Captured` describes evidence,
not activation or acceptance. Every executive channel requires the named
Landrat (Städteregionsrat for Aachen) with source-dated office evidence; every
council channel requires role/episode and independent reconciliation in addition
to the historical availability shown here.

| Code | Required jurisdiction | Executive evidence | Council 2020 / 2025 evidence |
|---|---|---|---|
| `05154` | Kreis Kleve | Not qualified | Current member content captured; term history not qualified |
| `05158` | Kreis Mettmann | Not qualified | Published current/former-member targets; rosters not qualified |
| `05162` | Rhein-Kreis Neuss | Official executive page captured | XVIII/XVII tables captured; year mapping and parser layout open |
| `05166` | Kreis Viersen | Not qualified | 2020 OParl term captured; complete episodes and 2025 source open |
| `05170` | Kreis Wesel | Not qualified | Current grouped roster captured; 2020 not qualified |
| `05334` | Städteregion Aachen | Official executive page captured | Both selected-day historical tables captured; whole-term episodes open |
| `05358` | Kreis Düren | Official executive page captured | Council source not yet qualified |
| `05362` | Rhein-Erft-Kreis | Not qualified | Official discovery chain captured; roster/terms not qualified |
| `05366` | Kreis Euskirchen | Not qualified | Official frontend association captured; episodes/terms not qualified |
| `05370` | Kreis Heinsberg | Official executive page captured | Official SessionNet discovery; episodes/terms not qualified |
| `05374` | Oberbergischer Kreis | Not qualified | Both rendered term tables captured |
| `05378` | Rheinisch-Bergischer Kreis | Not qualified | Portal captured; roster/terms not qualified |
| `05382` | Rhein-Sieg-Kreis | Not qualified | Both rendered term tables captured in this continuation |
| `05554` | Kreis Borken | Not qualified | Both rendered term tables captured |
| `05558` | Kreis Coesfeld | Official executive page captured | Both rendered term tables captured |
| `05562` | Kreis Recklinghausen | Not qualified | Official portal returns JS shell; roster/terms not qualified |
| `05566` | Kreis Steinfurt | Official executive page captured | Current official roster captured; 2020 not qualified |
| `05570` | Kreis Warendorf | Not qualified | Both rendered term tables captured |
| `05754` | Kreis Gütersloh | Not qualified | Official portal captured; exact OParl association and episodes/terms open |
| `05758` | Kreis Herford | Not qualified | Official roster redirect denied 403; alternatives not qualified |
| `05762` | Kreis Höxter | Not qualified | Official portal returns JS shell; roster/terms not qualified |
| `05766` | Kreis Lippe | Not qualified | Both rendered term tables captured |
| `05770` | Kreis Minden-Lübbecke | Not qualified | Official ratsinfomanagement portal denied 403; alternatives not qualified |
| `05774` | Kreis Paderborn | Not qualified | Both rendered term tables captured in this continuation |
| `05954` | Ennepe-Ruhr-Kreis | Not qualified | Current table captured; term history not qualified |
| `05958` | Hochsauerlandkreis | Not qualified | Official ratsinfomanagement portal denied 403; alternatives not qualified |
| `05962` | Märkischer Kreis | Not qualified | Both selected-day historical tables captured; whole-term episodes open |
| `05966` | Kreis Olpe | Not qualified | Portal captured; one navigation target DNS failure; roster/terms open |
| `05970` | Kreis Siegen-Wittgenstein | Not qualified | Portal captured; stateful member navigation not qualified |
| `05974` | Kreis Soest | Not qualified | Body-search page captured; exact Kreistag member target unresolved |
| `05978` | Kreis Unna | Not qualified | Official redirect reached `/ri/`; public-only roster alternative not qualified |

No Kreis channel is independently reconciled or registered by this continuation.
Public-source usage rules and persistent identity qualification remain open.
The denied paths remain precise access blockers; unfetched alternatives remain
unknown. A1 cannot be closed from this register, and none of these statuses
authorizes an empty, guessed or disabled source adapter.
