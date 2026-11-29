"""Explicit official NRW mappings. Discovery URLs are re-read to select current terms."""

from __future__ import annotations

from dataclasses import dataclass

from limes.geo_scope import nrw_grossstaedte, nrw_kreise


@dataclass(frozen=True)
class Scope:
    code: str
    name: str
    url: str
    kind: str = "parliament"
    format: str | None = None
    parser_type: str | None = None
    item_parser_type: str | None = None
    allowed_hosts: tuple[str, ...] = ()
    body_id: str | None = None
    body_name: str | None = None
    term: str | None = None
    term_urls: tuple[tuple[str, str], ...] = ()
    organization_kinds: tuple[tuple[str, str], ...] = ()
    term_ids: tuple[tuple[str, str], ...] = ()
    group_parents: tuple[tuple[str, str], ...] = ()


# NRW product scope (BE-59): the Landtag in full, plus the federal bodies’
# NRW members selected at the source (Bundestag Land facet, Bundesrat Land page).
SCOPES = (
    Scope("bt", "Deutscher Bundestag", "https://www.bundestag.de/abgeordnete/biografien"),
    Scope(
        "nw",
        "Landtag Nordrhein-Westfalen",
        "https://www.landtag.nrw.de/home/der-landtag/abgeordnete-und--fraktionen/die-abgeordneten/abgeordnetensuche/liste-aller-abgeordneten.html",
    ),
    Scope(
        "br",
        "Bundesrat",
        "https://www.bundesrat.de/DE/bundesrat/mitglieder/mitglieder-node.html"
        "?param1=state-11&param3=Alle",
        "federal_council",
    ),
)

# BE-60 expansion: Landesregierung, Bezirksregierungen, RVR, LVR, LWL,
# 29 Großstädte, and 31 Kreise.
_REGIONAL_SCOPES: tuple[Scope, ...] = (
    Scope(
        "nw:05:landesregierung",
        "Landesregierung Nordrhein-Westfalen",
        "https://www.land.nrw/landeskabinett",
        kind="regional",
        parser_type="govt-directory",
        item_parser_type="govt-profile",
        allowed_hosts=("www.land.nrw",),
    ),
    Scope(
        "nw:059:bezirksregierung",
        "Bezirksregierung Arnsberg — Regierungspräsident",
        "https://www.bra.nrw.de/bezirksregierung/behoerdenleitung/der-regierungspraesident",
        kind="regional",
        parser_type="rp",
        allowed_hosts=("www.bra.nrw.de",),
    ),
    Scope(
        "nw:057:bezirksregierung",
        "Bezirksregierung Detmold — Regierungspräsidentin",
        "https://www.bezreg-detmold.nrw.de/wir-ueber-uns/regierungspraesidentin-anna-katharina-boelling",
        kind="regional",
        parser_type="rp",
        allowed_hosts=("www.bezreg-detmold.nrw.de",),
    ),
    Scope(
        "nw:051:bezirksregierung",
        "Bezirksregierung Düsseldorf — Regierungspräsident",
        "https://www.brd.nrw.de/Ueber-uns/Behoerdenleitung",
        kind="regional",
        parser_type="rp",
        allowed_hosts=("www.brd.nrw.de",),
    ),
    Scope(
        "nw:053:bezirksregierung",
        "Bezirksregierung Köln — Regierungspräsident",
        "https://www.bezreg-koeln.nrw.de/behoerde-und-gremien/behoerdenleitung/regierungspraesident",
        kind="regional",
        parser_type="rp",
        allowed_hosts=("www.bezreg-koeln.nrw.de",),
    ),
    Scope(
        "nw:055:bezirksregierung",
        "Bezirksregierung Münster — Regierungspräsident",
        "https://www.brms.nrw.de/bezirksregierung/behoerdenleitung/regierungspraesident",
        kind="regional",
        parser_type="rp",
        allowed_hosts=("www.brms.nrw.de", "www.bezreg-muenster.de"),
    ),
    Scope(
        "nw:05:rvr:executive",
        "Regionalverband Ruhr — Regionaldirektor",
        "https://www.rvr.ruhr/politik-regionalverband/ueber-uns/start-organisation/",
        kind="regional",
        parser_type="rvr-directory",
        allowed_hosts=("www.rvr.ruhr",),
    ),
    Scope(
        "nw:05:rvr:versammlung",
        "Regionalverband Ruhr — Verbandsversammlung",
        "https://ruhrparlament.de/api.php?json=true&id=committees&action=get&committee_id=VV",
        kind="regional",
        parser_type="rvr-json",
        allowed_hosts=("ruhrparlament.de",),
    ),
    Scope(
        "nw:05:lvr:executive",
        "Landschaftsverband Rheinland — Direktion",
        "https://www.lvr.de/lvr/ueber-uns/organisation/so-sind-wir-organisiert/",
        kind="regional",
        parser_type="lvr-directory",
        allowed_hosts=("www.lvr.de",),
    ),
    Scope(
        "nw:05:lvr:versammlung",
        "Landschaftsverband Rheinland — Landschaftsversammlung",
        "https://lavema.lvr.de/gremien/",
        kind="regional",
        parser_type="assembly",
        allowed_hosts=("lavema.lvr.de",),
    ),
    Scope(
        "nw:05:lwl:executive",
        "Landschaftsverband Westfalen-Lippe — Direktion",
        "https://www2.lwl.org/de/LWL/portal/der-lwl-im-ueberblick/organisationsstruktur/finanzen-und-personal/",
        kind="regional",
        parser_type="lwl-finance",
        allowed_hosts=("www2.lwl.org",),
    ),
    Scope(
        "nw:05:lwl:versammlung",
        "Landschaftsverband Westfalen-Lippe — Landschaftsversammlung",
        "https://www.politik.lwl.org/de/fraktionengruppen/",
        kind="regional",
        parser_type="assembly",
        allowed_hosts=("www.politik.lwl.org", "politik.lwl.org"),
    ),
)

_CITY_URLS: dict[str, tuple[str, tuple[str, ...]]] = {
    "05111000": ("https://www.duesseldorf.de/", ("www.duesseldorf.de",)),
    "05112000": ("https://www.duisburg.de/", ("www.duisburg.de", "sessionnet.owl-it.de")),
    "05113000": ("https://www.essen.de/", ("www.essen.de",)),
    "05114000": ("https://www.krefeld.de/", ("www.krefeld.de",)),
    "05116000": ("https://www.moenchengladbach.de/", ("www.moenchengladbach.de",)),
    "05117000": ("https://www.muelheim-ruhr.de/", ("www.muelheim-ruhr.de",)),
    "05119000": ("https://www.oberhausen.de/", ("www.oberhausen.de",)),
    "05120000": ("https://www.remscheid.de/", ("www.remscheid.de", "sessionnet.owl-it.de")),
    "05122000": ("https://www.solingen.de/", ("www.solingen.de",)),
    "05124000": ("https://www.wuppertal.de/", ("www.wuppertal.de",)),
    "05162024": ("https://www.neuss.de/", ("www.neuss.de", "ris-neuss.itk-rheinland.de")),
    "05170024": ("https://www.moers.de/", ("www.moers.de", "ris.moers.de")),
    "05314000": ("https://www.bonn.de/", ("www.bonn.de", "bonn.sitzung-online.de")),
    "05315000": ("https://www.stadt-koeln.de/", ("www.stadt-koeln.de",)),
    "05316000": ("https://www.leverkusen.de/", ("www.leverkusen.de",)),
    "05334002": ("https://www.aachen.de/", ("www.aachen.de", "ratsinfo.aachen.de")),
    "05378004": ("https://www.bergischgladbach.de/", ("www.bergischgladbach.de",)),
    "05512000": ("https://www.bottrop.de/", ("www.bottrop.de", "ratsinfo-bottrop.de")),
    "05513000": ("https://www.gelsenkirchen.de/", ("www.gelsenkirchen.de",)),
    "05515000": ("https://www.stadt-muenster.de/", ("www.stadt-muenster.de",)),
    "05562032": ("https://www.recklinghausen.de/", ("www.recklinghausen.de",)),
    "05711000": ("https://www.bielefeld.de/", ("www.bielefeld.de", "anwendungen.bielefeld.de")),
    "05774032": ("https://www.paderborn.de/", ("www.paderborn.de", "ratsinfo.paderborn.de")),
    "05911000": ("https://www.bochum.de/", ("www.bochum.de",)),
    "05913000": ("https://www.dortmund.de/", ("www.dortmund.de", "sessionnet.owl-it.de")),
    "05914000": ("https://www.hagen.de/", ("www.hagen.de",)),
    "05915000": ("https://www.hamm.de/", ("www.hamm.de", "ratsinfo.hamm.de")),
    "05916000": ("https://www.herne.de/", ("www.herne.de",)),
    "05970040": ("https://www.siegen.de/", ("www.siegen.de",)),
}

_KREIS_URLS: dict[str, tuple[str, tuple[str, ...]]] = {
    "05154": (
        "https://www.kreis-kleve.de/kreis-kleve/der-landrat",
        ("www.kreis-kleve.de", "kis.kreis-kleve.de"),
    ),
    "05158": (
        "https://www.kreis-mettmann.de/Kreis-Politik/Landr%C3%A4tin/",
        ("www.kreis-mettmann.de",),
    ),
    "05162": (
        "https://www.rhein-kreis-neuss.de/de/verwaltung-politik/behoerdenleitung/landraetin/",
        ("www.rhein-kreis-neuss.de", "session.rhein-kreis-neuss.de"),
    ),
    "05166": (
        "https://www.kreis-viersen.de/landkreis/verwaltungsfuehrung",
        ("www.kreis-viersen.de", "kis.kreis-viersen.de"),
    ),
    "05170": (
        "https://www.kreis-wesel.de/politik-verwaltung/ingo-brohl-landrat-kreis-wesel",
        ("www.kreis-wesel.de", "kis.kreis-wesel.de"),
    ),
    "05334": (
        "https://www.staedteregion-aachen.de/de/navigation/staedteregion/verwaltung/verwaltungsleitung/staedteregionsrat-dr-tim-gruettemeier",
        ("www.staedteregion-aachen.de", "gremieninfo.staedteregion-aachen.de"),
    ),
    "05358": ("https://www.kreis-dueren.de/kacheln/behoerdenleitung", ("www.kreis-dueren.de",)),
    "05362": (
        "https://www.rhein-erft-kreis.de/verwaltung/Landrat.php",
        ("www.rhein-erft-kreis.de",),
    ),
    "05366": (
        "https://www.kreis-euskirchen.de/themen/politik-verwaltung/landrat/",
        ("www.kreis-euskirchen.de", "sdnetrim.kdvz-frechen.de"),
    ),
    "05370": (
        "https://www.kreis-heinsberg.de/verwaltung/landrat.html",
        ("www.kreis-heinsberg.de",),
    ),
    "05374": (
        "https://www.obk.de/obk/kreis/verwaltung/landrat/index.shtml.de",
        ("www.obk.de", "sessionnet.owl-it.de"),
    ),
    "05378": (
        "http://www.rbk-direkt.de/landrat.aspx",
        ("www.rbk-direkt.de", "rbk-direkt.de", "rbk4.rbkdv.de"),
    ),
    "05382": (
        "https://www.rhein-sieg-kreis.de/micosites/landrat/index.php",
        ("www.rhein-sieg-kreis.de", "sessionnet.owl-it.de"),
    ),
    "05554": (
        "https://www.kreis-borken.de/de/kreispolitik/der-landrat.php",
        ("www.kreis-borken.de", "secure.kreis-borken.de"),
    ),
    "05558": (
        "https://www.kreis-coesfeld.de/politik/landrat",
        ("www.kreis-coesfeld.de", "kreistagsinfo.kreis-coesfeld.de"),
    ),
    "05562": (
        "https://www.kreis-re.de/Inhalte/Kreishaus/Politik/Landrat/index.asp?Z_highmain=1&Z_highsub=1&Z_highsubsub=0",
        ("www.kreis-re.de", "kvrecklinghausen.gremien.info"),
    ),
    "05566": (
        "https://www.kreis-steinfurt.de/kv_steinfurt/Politik/Landrat/",
        ("www.kreis-steinfurt.de",),
    ),
    "05570": ("https://www.kreis-warendorf.de/ueber-den-landrat-1", ("www.kreis-warendorf.de",)),
    "05754": (
        "https://www.kreis-guetersloh.de/unser-kreis/verwaltung/landraetinnen-und-landraete/",
        ("www.kreis-guetersloh.de", "ratsinfo.kreis-guetersloh.de", "sdnetrim.kdvz-frechen.de"),
    ),
    "05758": (
        "https://www.kreis-herford.de/KREIS-HERFORD/Kreis-und-Verwaltung/Landrat-und-Verwaltungs-leitung/",
        ("www.kreis-herford.de",),
    ),
    "05762": (
        "https://www.kreis-hoexter.de/politik--verwaltung/landrat",
        ("www.kreis-hoexter.de", "kreis-hoexter.gremien.info"),
    ),
    "05766": (
        "https://www.kreis-lippe.de/kreis-lippe/politik/landrat.php",
        ("www.kreis-lippe.de", "sessionnet.owl-it.de"),
    ),
    "05770": (
        "https://www.minden-luebbecke.de/politik/landrat-ali-dogan/",
        ("www.minden-luebbecke.de",),
    ),
    "05774": (
        "https://www.kreis-paderborn.de/kreis_paderborn/politik/landrat/",
        ("www.kreis-paderborn.de", "sessionnet.owl-it.de"),
    ),
    "05954": (
        "https://www.enkreis.de/politik-verwaltung/verwaltung/verwaltungsleitung/landrat",
        ("www.enkreis.de",),
    ),
    "05958": (
        "https://www.hochsauerlandkreis.de/hochsauerlandkreis/politik-und-verwaltung/der-landrat/vita-thomas-grosche",
        ("www.hochsauerlandkreis.de",),
    ),
    "05962": (
        "https://www.maerkischer-kreis.de/der-kreis/der-landrat",
        ("www.maerkischer-kreis.de", "www.maerkischer-kreis.sitzung-online.de"),
    ),
    "05966": (
        "https://kreis-olpe.de/Kreistag/Landrat/",
        ("kreis-olpe.de", "gremien.kreis-olpe.de"),
    ),
    "05970": (
        "https://www.siegen-wittgenstein.de/Kreisverwaltung/Landrat-und-Politik/Landrat/",
        ("www.siegen-wittgenstein.de", "gremien.siegen-wittgenstein.de"),
    ),
    "05974": (
        "https://www.kreis-soest.de/politik-verwaltung/politik/landrat/landrat",
        ("www.kreis-soest.de", "www.kreis-soest.sitzung-online.de"),
    ),
    "05978": ("https://www.kreis-unna.de/Gesellschaft/Politik/Landrat/", ("www.kreis-unna.de",)),
}


def _build_city_scopes() -> tuple[Scope, ...]:
    scopes: list[Scope] = []
    for city in nrw_grossstaedte():
        url, allowed = _CITY_URLS.get(city.identifier, (f"https://www.{city.name.lower()}.de/", ()))
        scopes.append(
            Scope(
                code=f"nw:{city.identifier}:city",
                name=f"{city.name} — Rat und Verwaltung",
                url=url,
                kind="council",
                allowed_hosts=allowed,
                body_id=f"nw:{city.identifier}:council",
                body_name=f"Rat der Stadt {city.name}",
            )
        )
    return tuple(scopes)


def _build_kreis_scopes() -> tuple[Scope, ...]:
    scopes: list[Scope] = []
    for kreis in nrw_kreise():
        default_url = f"https://www.{kreis.name.lower()}.de/"
        url, allowed = _KREIS_URLS.get(kreis.identifier, (default_url, ()))
        name = (
            "Städteregion Aachen — Städteregionstag und Städteregionsrat"
            if kreis.identifier == "05334"
            else f"{kreis.name} — Kreistag und Landrat"
        )
        body_name = (
            "Städteregionstag Aachen"
            if kreis.identifier == "05334"
            else f"Kreistag {kreis.name}"
        )
        scopes.append(
            Scope(
                code=f"nw:{kreis.identifier}:kreis",
                name=name,
                url=url,
                kind="council",
                allowed_hosts=allowed,
                body_id=f"nw:{kreis.identifier}:kreistag",
                body_name=body_name,
            )
        )
    return tuple(scopes)


EXPANSION_SCOPES: tuple[Scope, ...] = (
    *_REGIONAL_SCOPES,
    *_build_city_scopes(),
    *_build_kreis_scopes(),
)

ALL_SCOPES: tuple[Scope, ...] = (*SCOPES, *EXPANSION_SCOPES)
BY_CODE: dict[str, Scope] = {scope.code: scope for scope in SCOPES}
CATALOGUE_BY_CODE: dict[str, Scope] = {scope.code: scope for scope in ALL_SCOPES}
