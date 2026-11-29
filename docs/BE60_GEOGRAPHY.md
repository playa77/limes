# BE-60 geography and election qualification

Qualification date: 2026-11-28. This is A1 reference evidence, not complete
BE-60 acceptance or a production acquisition. Branch:
`codex/be-60-nrw-officeholders`; root verified live base `6db52a9c3d64`.

## Population and administrative identifiers

The pinned population reference is IT.NRW table **12411-e01c**, population
on **2026-06-30**, acquired from the official
[municipal population page](https://statistik.nrw/gesellschaft-und-staat/gebiet-und-bevoelkerung/bevoelkerung/bevoelkerung-nach-gemeinden).
The page explicitly links the [CSV download](https://statistik.nrw/download/table/csv/20200a7e-3bd7-4db9-8b57-0ae6344ed97f).
Despite its URL, the download returns a ZIP containing
`12411-e01c_1795901073345_de.csv`; archive the exact ZIP as well as its extracted
CSV. Its footer says `Stand: 28.11.2026 / 22:24:30` and explicitly grants
**Datenlizenz Deutschland – Namensnennung – Version 2.0**. That timestamp is the
publication/extraction display, not an individual officeholder service date.
The table also contains 2025-12-31; transformation selects only the first overall
population column, 2026-06-30.

The contemporary table omits AGS. Municipality codes and county associations
come from the alphabetical municipal index, printed pages 34–43, of the official
IT.NRW report *Bevölkerung der Gemeinden Nordrhein-Westfalens am 30. Juni 2025*,
article A123 2025 21, published **November 2025** (no exact publication day stated).
The exact preserved [official PDF](https://www.statistischebibliothek.de/mir/servlets/MCRFileNodeServlet/NWHeft_derivate_00022899/a123202521.pdf)
also explicitly grants the same dl-de/by-2-0 licence on its imprint. Its
population counts are **not** used to select the newer reference set.

The retired webshop URL `https://webshop.it.nrw.de/gratis/A129%20202521.pdf`
returns HTML from the redesigned statistics site, not a PDF. Preserved bytes are
named `.redirect.html`; they are not qualified population evidence. The first
sandbox request could not resolve that host; the authorized network request
succeeded but revealed the redirect. No request was retried after denied access.

`work/be60/geography/derive.py` is an offline, stdlib-only derivation. It parses
AGS/name/county columns from `pdftotext -layout` output, joins all **396** names
to the new CSV, checks that every municipality resolves, selects population
**>=100000**, and writes `grossstaedte.csv`, `kreise.csv` and
`regierungsbezirke.csv`. Normalization removes administrative name qualifiers;
it explicitly handles the source's `ab 21.10.2009` Aachen-region qualifiers and
`Fröndenberg / Ruhr` spacing. County identifiers are the five-digit AGS prefixes
of their constituent municipalities; Regierungsbezirk identifiers are their
three-digit prefixes, with names reconciled against both official references.
No nationwide dataset was acquired.

The resulting **29 Großstädte** are:

Düsseldorf, Duisburg, Essen, Krefeld, Mönchengladbach, Mülheim an der Ruhr,
Oberhausen, Remscheid, Solingen, Wuppertal, Neuss, Moers, Bonn, Köln, Leverkusen,
Aachen, Bergisch Gladbach, Bottrop, Gelsenkirchen, Münster, Recklinghausen,
Bielefeld, Paderborn, Bochum, Dortmund, Hagen, Hamm, Herne and Siegen.

Gütersloh is **99893** at the selected reference date and is outside this pinned
threshold set. A 30-city list derived from the older June 2025 table would be a
different dated scope. This does not authorize dropping any already-registered
source. The normalized CSV records every selected city's AGS and exact count.

There are **31 Kreise**, including **05334 Städteregion Aachen**. Aachen city is
**05334002**, population **263228**, and remains a separate required city
jurisdiction. Its inclusion in the Städteregion does not replace either required
institution. The five Regierungsbezirke are **051 Düsseldorf, 053 Köln,
055 Münster, 057 Detmold, 059 Arnsberg**. CSVs contain the complete county set.

## Election datasets and their limits

The official [IT.NRW elections page](https://statistik.nrw/gesellschaft-und-staat/wahlen)
links the [municipal results index](https://www.wahlergebnisse.nrw/kommunalwahlen/index.shtml).
Its [2020 index](https://www.wahlergebnisse.nrw/kommunalwahlen/2020/index.shtml)
and [2025 index](https://www.wahlergebnisse.nrw/kommunalwahlen/2025/index.shtml)
expose final-results person, vote and seat downloads. Captured exact person data:

- [2020 cities/counties](https://www.wahlergebnisse.nrw/kommunalwahlen/2020/KW20_pers_insgesamt.txt)
- [2025 cities/counties](https://www.wahlergebnisse.nrw/kommunalwahlen/2025/KW25_pers_insgesamt.txt)
- [2025 municipalities](https://www.wahlergebnisse.nrw/kommunalwahlen/2025/KW25_pers_gemeinden.txt)

These semicolon files identify final results, election dates (first ballot and
runoff), administrative election number/name, two candidate names, their
nomination carriers and vote percentages. Neither the `OB_LR_Name` nor `BM_Name`
column is inherently the elected winner. Krefeld 2025 lists Kühn in the first
column with 45.0%, and Meyer as `Stichwahlkandidat` with 55.0%. Aachen similarly
lists Keupen 44.0% and Ziemons 56.0%. A parser must evaluate the applicable final
ballot, retain both candidates and distinguish election outcome from service.

No-election rows explicitly contain `Es findet keine Wahl statt`, including
Kleve and Minden-Lübbecke counties in 2025 and Gütersloh municipality. They cannot
supply a missing elected person, and cannot invalidate a current official roster.
Aachen uses the election-specific legacy number **313000**, distinct from its
population AGS **05334002**; blind `05` prefixing would create an incorrect key.
The mapping must be explicit. The Städteregion remains separate.

These files contain no appointment/assumption-of-office evidence, resignation
dates, individual service episodes, council membership lists, honorary mayors,
committee memberships, Fraktionen or Bezirksbürgermeister. The indices also link
aggregate seat/vote files, but those were not downloaded within this bounded
qualification: a legal/election seat total cannot reconcile an actual serving
roster. The 2020 municipal person file is discovered but not captured. Election
licence terms were **not verified** from these captured files; do not inherit the
population licence by assumption. These are precise remaining acquisition/legal
qualification gaps for an election adapter, not permission to fabricate coverage.

## Evidence and bounded checks

Exact public bytes, extracted reference, derivation script, normalized outputs
and SHA-256 inventory are under ignored `work/be60/geography/` (local supporting
evidence, not tracked fixtures). `manifest.json` records origin URLs, sizes,
hashes and filesystem retrieval completion times in UTC; those completion times
are not source publication dates. Copy qualified bytes and provenance into
reviewable tracked fixtures/reference locations before implementation depends
on them; this document alone does not make ignored raw files durable.

Provider ownership was exclusive during qualification: one in-flight request,
at least one second between request starts, maximum 50 requests/10 minutes,
maximum two transient attempts per URL with at least five seconds plus jitter
or longer Retry-After. Actual HTTP acquisition used 13 requests total including
one DNS failure and one 404 discovery miss; no transport retries beyond the
network-permission correction. Six were against wahlergebnisse.nrw. No paid
model calls, ingestion jobs, private credentials or production data were used.
The mistaken `/gesellschaft-und-staat/wahlen/kommunalwahlen` returned 404;
following the observed `/gesellschaft-und-staat/wahlen` link succeeded.

Verification: offline derivation completed with **396 distinct matched AGS,
31 county prefixes, 29 threshold cities**. Every selected row has a nonempty
8-digit NRW AGS, integer count and 2026-06-30 reference date. No production code,
registry or shared scope module changed. This qualification does not establish
that every required official officeholder source/channel/term is available.

## Implemented geography support (BE-60 supporting step)

`limes.geo_scope` now owns the packaged normalized reference
`src/limes/reference/nrw_officeholders_2026-06-30.csv` and its provenance JSON.
`nrw_grossstaedte()`, `nrw_kreise()` and `nrw_regierungsbezirke()` return immutable
`AdministrativeArea` records with exact level-specific identifiers;
`is_nrw_grossstadt()` checks municipal AGS membership without conflating Aachen
city and its county. Existing geo identifiers and address behavior are preserved.
The CSV parser rejects malformed/duplicate identifiers, wrong level precision,
invalid dates and city populations below the agreed threshold.

The exact official population CSV is also tracked at
`tests/fixtures/geo_scope/itnrw_12411-e01c_2026-11-28.csv`; the raw PDF/ZIP remain
in the local evidence directory with original URL and SHA-256 in packaged
provenance. The PDF is not bundled into the runtime package. Full offline AGS
re-derivation still requires the archived PDF (available locally and at its
provenance URL); the runtime accessor itself performs no network requests.

Seven behavior/validation cases were observed failing before implementation,
then passing. Scoped Ruff and mypy checks pass. A bounded legacy API smoke check
verified NRW address and NUTS membership, original canonical source identifiers,
and the 29/31/5 level cardinalities. The root BE-60 candidate run remains the
authoritative full-package validation; these checks do not complete A1–A6.
