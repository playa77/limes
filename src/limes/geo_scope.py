"""Nordrhein-Westfalen product scope (BE-59): the single owner of NRW identifiers.

Adapters select NRW at the source with these constants; none restates them. The
postcode membership test reads the pinned GISCO extract under
`limes/reference/` (see `tools/build_nrw_postcodes.py`), never the network.
"""

from __future__ import annotations

import csv
import unicodedata
from dataclasses import dataclass
from datetime import date
from functools import cache
from importlib.resources import files

GEO_SCOPE_VERSION = "nrw-v1"
NAME = "Nordrhein-Westfalen"
NUTS1 = "DEA"
ISO_3166_2 = "DE-NW"
COUNTRY_ISO2 = "DE"
WIKIDATA_QID = "Q1198"
OSM_RELATION_ID = 62761
OSM_AREA_ID = 3_600_000_000 + OSM_RELATION_ID
# South, west, north, east; covers the NRW administrative boundary. Overpass
# queries additionally intersect it with OSM_AREA_ID, so border spill is excluded.
BBOX = "50.32,5.86,52.54,9.47"
POSTCODE_REFERENCE = "nrw_postcodes_gisco_2024.csv"


def is_nrw_nuts(code: str | None) -> bool:
    return bool(code) and str(code).upper().startswith(NUTS1)


@cache
def postcode_table() -> dict[str, str]:
    """Postcode -> NUTS-3 for every NRW postcode in the pinned GISCO extract."""
    text = files("limes.reference").joinpath(POSTCODE_REFERENCE).read_text(encoding="utf-8")
    return {row["POSTCODE"]: row["NUTS3_2024"] for row in csv.DictReader(text.splitlines())}


def _fold(value: str) -> str:
    plain = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return " ".join(plain.casefold().replace("-", " ").split())


@cache
def municipality_names() -> frozenset[str]:
    """Folded NRW municipality names ("Aachen, Stadt" -> "aachen")."""
    text = files("limes.reference").joinpath(POSTCODE_REFERENCE).read_text(encoding="utf-8")
    return frozenset(
        _fold(row["LAU_NAME"].split(",", 1)[0]) for row in csv.DictReader(text.splitlines())
    )


def address_in_nrw(country: str | None, postcode: str | None, city: str | None = None) -> bool:
    """Authoritative NRW membership for a postal address.

    A German postcode decides on its own. Only when the address has no postcode
    does an exact (accent/case-folded) NRW municipality name count.
    """
    if (country or "").strip().upper() not in ("DE", "DEU", "GERMANY", "DEUTSCHLAND"):
        return False
    code = "".join(ch for ch in (postcode or "") if ch.isdigit())
    if code:
        return code in postcode_table()
    return bool(city) and _fold(str(city)) in municipality_names()


@dataclass(frozen=True)
class AdministrativeArea:
    """A qualified jurisdiction; identifier precision distinguishes its level."""

    identifier: str
    name: str
    level: str
    population: int | None = None
    reference_date: date | None = None


def parse_officeholder_geography(text: str) -> tuple[AdministrativeArea, ...]:
    """Read the pinned NRW reference, failing closed on ambiguous scope rows."""
    reader = csv.DictReader(text.splitlines(), delimiter=";")
    if reader.fieldnames != ["identifier", "name", "level", "population", "reference_date"]:
        raise ValueError("Invalid officeholder geography header")
    areas: list[AdministrativeArea] = []
    seen: set[str] = set()
    widths = {"city": 8, "county": 5, "region": 3}
    for row in reader:
        identifier, name, level = row["identifier"], row["name"], row["level"]
        if (
            None in row or any(value is None for value in row.values())
            or level not in widths or not name.strip() or name != name.strip()
            or not identifier.isascii() or not identifier.isdigit()
            or not identifier.startswith("05") or len(identifier) != widths.get(level)
            or identifier[:3] not in ("051", "053", "055", "057", "059")
            or identifier in seen
        ):
            raise ValueError("Invalid or duplicate NRW administrative identifier")
        population = None
        reference_date = None
        if level == "city":
            if not row["population"].isascii() or not row["population"].isdigit():
                raise ValueError("Invalid city population")
            population = int(row["population"])
            reference_date = date.fromisoformat(row["reference_date"])
            if population < 100_000 or reference_date.isoformat() != row["reference_date"]:
                raise ValueError("City is outside the dated population threshold")
        elif row["population"] or row["reference_date"]:
            raise ValueError("Population threshold belongs only to city rows")
        areas.append(AdministrativeArea(identifier, name, level, population, reference_date))
        seen.add(identifier)
    if not areas:
        raise ValueError("Empty officeholder geography")
    return tuple(areas)


@cache
def _officeholder_geography() -> tuple[AdministrativeArea, ...]:
    text = files("limes.reference").joinpath("nrw_officeholders_2026-06-30.csv").read_text(
        encoding="utf-8"
    )
    return parse_officeholder_geography(text)


def nrw_grossstaedte() -> tuple[AdministrativeArea, ...]:
    """Cities with at least 100,000 residents at the pinned IT.NRW date."""
    return tuple(area for area in _officeholder_geography() if area.level == "city")


def nrw_kreise() -> tuple[AdministrativeArea, ...]:
    """All 31 Kreise, including Städteregion Aachen as its own jurisdiction."""
    return tuple(area for area in _officeholder_geography() if area.level == "county")


def nrw_regierungsbezirke() -> tuple[AdministrativeArea, ...]:
    """The five Regierungsbezirke with their three-digit administrative codes."""
    return tuple(area for area in _officeholder_geography() if area.level == "region")


def is_nrw_grossstadt(ags: str | None) -> bool:
    """Exact municipal AGS membership; county and legacy election IDs do not match."""
    return any(area.identifier == ags for area in nrw_grossstaedte())
