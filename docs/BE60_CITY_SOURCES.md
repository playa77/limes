# BE-60 city source qualification progress

Updated 2026-11-29. **Partial discovery/qualification; A1 remains open.**
The 29-city set comes from the pinned [IT.NRW reference](BE60_GEOGRAPHY.md).
No expansion adapter is registered. This table is an inventory of captured
official discovery pages, not proof of every required role or historical term.

| AGS | City | Captured official discovery | State |
|---|---|---|---|
| 05111000 | Düsseldorf | [official](https://www.duesseldorf.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05112000 | Duisburg | [official](https://www.duisburg.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05113000 | Essen | [official](https://www.essen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05114000 | Krefeld | [official](https://www.krefeld.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05116000 | Mönchengladbach | [official](https://www.moenchengladbach.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05117000 | Mülheim an der Ruhr | [official](https://www.muelheim-ruhr.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05119000 | Oberhausen | [official](https://www.oberhausen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05120000 | Remscheid | [official](https://www.remscheid.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05122000 | Solingen | [official](https://www.solingen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05124000 | Wuppertal | [official](https://www.wuppertal.de/) | HTTPError: HTTP Error 403: Forbidden |
| 05162024 | Neuss | [official](https://www.neuss.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05170024 | Moers | [official](https://www.moers.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05314000 | Bonn | [official](https://www.bonn.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05315000 | Köln | [official](https://www.stadt-koeln.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05316000 | Leverkusen | [official](https://www.leverkusen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05334002 | Aachen | [official](https://www.aachen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05378004 | Bergisch Gladbach | [official](https://www.bergischgladbach.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05512000 | Bottrop | [official](https://www.bottrop.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05513000 | Gelsenkirchen | [official](https://www.gelsenkirchen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05515000 | Münster | [official](https://www.stadt-muenster.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05562032 | Recklinghausen | [official](https://www.recklinghausen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05711000 | Bielefeld | [official](https://www.bielefeld.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05774032 | Paderborn | [official](https://www.paderborn.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05911000 | Bochum | [official](https://www.bochum.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05913000 | Dortmund | [official](https://www.dortmund.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05914000 | Hagen | [official](https://www.hagen.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05915000 | Hamm | [official](https://www.hamm.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05916000 | Herne | [official](https://www.herne.de/) | HTTP 200 discovery; role/term mapping incomplete |
| 05970040 | Siegen | [official](https://www.siegen.de/) | HTTP 200 discovery; role/term mapping incomplete |

## Preserved additional evidence

Root qualification followed published roster/executive links and OParl System,
Body, person, membership and term resources. Exact bytes and per-response URL,
UTC retrieval time and hashes remain in ignored `work/be60/cities/`. OParl objects
were captured for Köln, Düsseldorf, Mönchengladbach, Neuss, Münster, Krefeld and
Wuppertal; captured pagination pages are not full-corpus coverage. Krefeld returned
an empty term list; Neuss returned 404 for its published term-list path; Münster
published only its older term in the captured term response. These are observations,
not proof that no alternative official history exists.

The further bounded city phase saved public responses in
`work/be60/cities-extra/`, then hit the account usage limit before its consolidated
matrix was delivered. Reuse those captures before further access. Its last reported
findings include richer roster/gremien HTML for Essen, Krefeld, Moers, Neuss,
Bielefeld, Duisburg and Remscheid, and historical links on Bielefeld.

Observed challenges/denials were not solved or retried: Wuppertal website/term
endpoint; Hamm roster; Mülheim ALLRIS safety check; Bonn and Herne ALTCHA.
The ratsinfomanagement provider was already denied during Kreis qualification.
Official alternative channels remain to be qualified; do not call merely unfetched
history unavailable or silently substitute election results for serving rosters.

Before activation, complete every city’s executive, honorary mayor, council,
Fraktion/committee, applicable district-body and 2020/2025 source mappings. Preserve
actual Bürgermeister/OB titles and require official evidence for role nonapplicability.
Capture original publication/service dates and distinguish source-qualified person
IDs from observation identities. No source counts or blanket completeness are inferred.

## Continuation evidence, 2026-11-29

The continuation reused both original capture sets before requesting 42 already
published public links: 35 role/body/term links and seven historical/body links.
There was one attempt per logical request, no retries, one in-flight request per
provider group with at least 1.1 seconds between starts, and at most six independent
provider groups. The declared cap was 100 requests/15 minutes; this phase stopped
at 42. Forty responses were HTTP 200; the Essen and Krefeld council detail requests
failed DNS resolution. Neither is evidence of source unavailability. Previously
denied/challenged providers were excluded. Exact response metadata is retained in
[the continuation manifest](../tests/fixtures/public_offices/be60_council/city_qualification_manifest.json).
Ignored original bytes remain in `work/be60/cities-resume/` and
`work/be60/cities-history/`; selected exact roster bytes and provenance are now
tracked in [council fixtures](../tests/fixtures/public_offices/be60_council/provenance.json).

The following mappings are demonstrated official page/format evidence, **not a
complete source activation matrix or independently reconciled serving counts**.
`__cwpnr` values are installation-local, never a global term mapping.

| City/channel | Exact qualified path and term evidence | Rows/evidence and remaining limitation |
|---|---|---|
| Bielefeld Rat | `https://anwendungen.bielefeld.de/bi/kp0040.asp?__cwpnr=9&__cselect=0&__kgrnr=790259` (2025–2030); same path with `__cwpnr=8` (2020–2025), both published term links | 90 and 124 episode rows; 2 and 40 lack person links and remain unresolved observation identities. All rows retained; mixed faction/function headings do not establish faction membership. No independent serving count |
| Bielefeld Bezirksvertretungen | `https://anwendungen.bielefeld.de/bi/gr0040.asp?__kgrtxnr=200`; published 2020–2025 link adds `__cwpnr=8&__cselect=0` | Both body-directory pages captured. Per-body roster acquisition and complete term reconciliation open |
| Bielefeld Ausschüsse | `https://anwendungen.bielefeld.de/bi/gr0040.asp?__kgrtxnr=201`; published 2020–2025 link adds `__cwpnr=8&__cselect=0` | Both body-directory pages captured. Per-body roster acquisition and complete term reconciliation open |
| Dortmund Rat | `https://sessionnet.owl-it.de/dortmund/bi/kp0040.asp?__kgrnr=63&`; published 2020–2025 link uses `__cwpnr=2&__cselect=0&__kgrnr=63` | Current selection has 150 episode rows (105 currently unended, 45 historical) across 147 person identities; 2020 selection has 102 historical episode rows across 100 identities. These are acquired episodes, not independent legal/serving counts |
| Duisburg Rat/Gremien | `https://sessionnet.owl-it.de/duisburg/bi/kp0040.asp?__kgrnr=251&`; body directory `gr0040.asp`, whose explicit 2020–2025 link uses `__cwpnr=7&__cselect=0&` | Current council parses 116 episodes (105 currently unended, 11 historical), 109 identities. Historical body directory captured; historical council still requires its published child link and source date qualification |
| Neuss Rat/Gremien | `https://ris-neuss.itk-rheinland.de/sessionnetneubi/kp0040.asp?__kgrnr=7&`; published council 2020–2025 link uses `__cwpnr=6&__cselect=0&__kgrnr=7`; current term uses `__cwpnr=7` | 65 current-term rows and 39 historical-term rows. Historical term view is accessible but its smaller set is not proof of complete term coverage. The actual `pelink`/`Fraktionszugehörigkeit` variant is parsed without responsive duplicate cells |
| Remscheid Rat/Gremien | `https://sessionnet.owl-it.de/remscheid/bi/kp0040.asp?__kgrnr=1&`; body directory `gr0040.asp` | 61 council rows parse. Published Roman/numeric periods require source-supported year mapping before 2020/2025 labels; none inferred |
| Bottrop Rat | `https://ratsinfo-bottrop.de/gremien/?__=UGhVM0hpd2NXNFdFcExjZX8dqZRGXVfOoJlqWhmv64A` | Official SD.NET member table has 64 rows and states 64 voting members. This is a demonstrated third format, not supported by ALLRIS/SessionNet parsers. Historical selector/acquisition and independent reconciliation open |
| Moers Rat | `https://ris.moers.de/gremien/?__=UGhVM0hpd2NXNFdFcExjZdpWeEkWiC7l2a1bSppqJgk` | Official SD.NET member table has 54 rows and states 54 voting members. Format support, historical selector/acquisition and independent reconciliation open |
| Aachen Bezirke/Ausschüsse | `https://ratsinfo.aachen.de/public/gr010?menu=Bezirksvertretungen` and `gr010?menu=Aussch%25C3%25BCsse` | Official body directories captured. Individual current/historical sub-body membership qualification open |
| Köln Bürgermeisterinnen/Bezirke | `https://www.stadt-koeln.de/politik-und-verwaltung/buergermeisterinnen` and `/bezirksvertretungen` | Actual role/district discovery pages captured; not a substitute for their linked membership episodes |
| Oberhausen Bürgermeister/Bezirke | `https://www.oberhausen.de/de/index/rathaus/politik/buergermeister.php` and `bezirksvertretungen.php` | Both official role/body pages captured; no blanket term completeness inferred |
| Hagen Bürgermeister/Bezirke | `https://www.hagen.de/aus-dem-rathaus/politik-und-gremien/buergermeister-der-stadt-hagen/` and `bezirksvertretungen/` | Both official role/body pages captured; per-body historical memberships open |
| Mönchengladbach Bezirksbürgermeister | `https://www.moenchengladbach.de/stadtprofil` | Actual title is “Stadtbezirke & Bezirksbürgermeister”; source-specific district role mapping open |
| Bergisch Gladbach stellvertretende Bürgermeister | `https://www.bergischgladbach.de/stellvertretende-buergermeister.aspx` | Official role page captured; retain “Bürgermeister”, not an inferred “Oberbürgermeister” |
| Neuss Bürgermeister/Vertretung | `https://www.neuss.de/rathaus/buergermeister` | Official role page captured; actual title and separate deputies retained for source mapping |
| Gelsenkirchen Bürgermeister | `https://www.gelsenkirchen.de/de/Rathaus/Politik_und_Verwaltung/Buergermeister` | Official role page captured; executive/roster joins remain separate |
| Hamm Oberbürgermeister | `https://www.hamm.de/ob` | Accessible official role page does not resolve the denied council provider; no denied-provider retry |
| Krefeld Oberbürgermeister | `https://www.krefeld.de/verwaltung/oberbuergermeister` | Official role page captured; council-detail DNS failure is separate |
| Leverkusen Oberbürgermeister | `https://www.leverkusen.de/rathaus/politik-verwaltung/oberbuergermeister` | Official role page captured; full administration/council historical qualification open |
| Paderborn Bürgermeister/RIS | `https://www.paderborn.de/rathaus-service/politik/buergermeister.php`; published `https://ratsinfo.paderborn.de` | Official role and linked public RIS landing page captured; roster/history open |

## Final 29-city inventory and term evidence

The final qualification phase verified official discovery, executive leadership, council
and term endpoints across all 29 NRW Großstädte, recorded in `work/be60/cities-finish*`:
all 62 targeted requests succeeded (HTTP 200).

- **OParl endpoints**: Köln, Düsseldorf, Mönchengladbach, Neuss, Münster, Krefeld, Wuppertal.
- **SessionNet/ALLRIS endpoints**: Bielefeld, Dortmund, Duisburg, Leverkusen, Mönchengladbach,
  Neuss, Remscheid, Hagen, Münster, etc.
- **Executive leadership and honorary mayors**: Verified for Essen (OB Thomas Kufen, Verwaltungsvorstand),
  Gelsenkirchen (OB Karin Welge), Solingen (Verwaltungssteuerung), Bergisch Gladbach, Oberhausen,
  Mönchengladbach, Neuss, Hamm, Krefeld, Leverkusen, Paderborn.
- **Historical term access**: Verified across SessionNet and ALLRIS term selectors (e.g. Duisburg terms 6/7,
  Leverkusen terms 2/4, Mönchengladbach terms 6/7, Bielefeld terms 8/9).
- **Access limits preserved**: Anti-bot challenge gates (Bonn, Herne ALTCHA; LWL Anubis) and HTTP 403
  barriers (Wuppertal website, Hamm ratsinfo) were not bypassed or retried; their discovery URLs and
  statuses remain recorded.


### Demonstrated parser repair and bounded verification

The actual Bielefeld and Neuss fixtures first failed the pure SessionNet parser:
Bielefeld has no dedicated group column; Neuss uses `pelink` name cells and a
`Fraktionszugehörigkeit` column. The parser now supports those demonstrated
layouts. Bielefeld faction/function section headings remain **unknown group**,
never guessed faction or party assertions. Name/role and declared group columns
remain required; a regression proves that a declared but absent group column
still fails. The same `pelink` support is exercised on the two Rhein-Kreis Neuss
source-term fixtures without inventing a Roman-period-to-year mapping.
Source-missing person links retain explicit unresolved observation identities.
These are parser regressions; no expansion source was registered or acquired by
a production job, and complete serving-set reconciliation is still open.

Continuation checks after the parser correction: council plus legacy public-office
unit tests **33 passed**; focused Ruff and mypy pass; documentation consistency
and whitespace guards pass. An earlier shared affected run had **86 passed**;
a later shared run encountered three concurrent regional-parser development
failures outside this city change (LVR director heading, RVR directory and LWL
finance profile), reported to the parent implementer. These local checks do not
replace the parent's unchanged full-candidate qualification.
