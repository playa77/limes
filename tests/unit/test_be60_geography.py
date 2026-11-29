"""Pinned geography boundaries must not turn counties into city jurisdictions."""
from datetime import date

import pytest

from limes import geo_scope


def test_city_selection_uses_dated_population_and_municipal_identifier():
    cities = {area.identifier: area for area in geo_scope.nrw_grossstaedte()}
    assert geo_scope.is_nrw_grossstadt('05334002')
    assert not geo_scope.is_nrw_grossstadt('05334')
    assert not geo_scope.is_nrw_grossstadt('05754008')  # Gütersloh: 99,893
    assert cities['05334002'].population == 263228
    assert cities['05334002'].reference_date == date(2026, 6, 30)
    assert {area.identifier: area.name for area in geo_scope.nrw_kreise()}['05334'] == (
        'Städteregion Aachen'
    )
    assert {area.identifier: area.name for area in geo_scope.nrw_regierungsbezirke()}[
        '053'
    ] == 'Köln'


@pytest.mark.parametrize('row', [
    '05334002;Aachen;city;99999;2026-06-30',
    '05334;Aachen;city;263228;2026-06-30',
    '05334002;Aachen;city;263228;2026-02-30',
    '05334;Städteregion Aachen;county;263228;2026-06-30',
    '05334002;Aachen;city;263228;2026-06-30\n05334002;Other;city;263228;2026-06-30',
])
def test_reference_parser_fails_closed_on_wrong_scope_or_ambiguous_rows(row):
    with pytest.raises(ValueError):
        geo_scope.parse_officeholder_geography(
            'identifier;name;level;population;reference_date\n' + row
        )


def test_threshold_includes_exactly_one_hundred_thousand():
    areas = geo_scope.parse_officeholder_geography(
        'identifier;name;level;population;reference_date\n'
        '05111000;Example;city;100000;2026-06-30'
    )
    assert areas[0].population == 100000
