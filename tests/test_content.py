from copy import deepcopy
from typing import cast

import pytest

from core.models import HexCoords, Province, Resources, Terrain
from core.render.content import (
    TERRAIN_CODE,
    HexContent,
    MapMode,
    province_content,
    resources_str,
    terrain_str,
)


def make_province(
    terrain: Terrain = Terrain.LOWLAND,
    resources: Resources | None = None,
    controlled_by: str | None = None,
    building: str | None = None,
    hidden_tag: str | None = None,
) -> Province:
    return Province(
        id='0_0',
        coords=HexCoords(0, 0),
        terrain=terrain,
        resources=resources if resources is not None else Resources(),
        controlled_by=controlled_by,
        building=building,
        hidden_tag=hidden_tag,
    )


def test_terrain_codes_cover_every_terrain() -> None:
    missing = set(Terrain) - set(TERRAIN_CODE)

    assert not missing


def test_terrain_str_returns_short_code() -> None:
    assert terrain_str(Terrain.FOREST) == 'FRS'


def test_terrain_str_returns_long_name() -> None:
    assert terrain_str(Terrain.HOT_SPRING, short=False) == 'hot_spring'


def test_resources_str_short_formats_all_resources() -> None:
    resources = Resources(supply=2, fuel=1, goods=0)

    assert resources_str(resources) == 'F2 U1 G0'


def test_resources_str_long_has_no_leading_space() -> None:
    resources = Resources(supply=2, fuel=1, goods=0)

    assert resources_str(resources, short=False) == 'supply 2, fuel 1, goods 0'


@pytest.mark.parametrize('mode', list(MapMode))
def test_each_mode_returns_hex_content(mode: MapMode) -> None:
    content = province_content(make_province(), mode)

    assert isinstance(content, HexContent)


def test_terrain_mode_returns_short_code() -> None:
    content = province_content(make_province(Terrain.FOREST), MapMode.TERRAIN)

    assert content.lines == ('FRS',)


def test_terrain_mode_can_use_long_name() -> None:
    content = province_content(
        make_province(Terrain.HOT_SPRING),
        MapMode.TERRAIN,
        short=False,
    )

    assert content.lines == ('hot_spring',)


def test_resources_mode_returns_one_line_per_resource() -> None:
    province = make_province(resources=Resources(supply=2, fuel=1, goods=0))

    content = province_content(province, MapMode.RESOURCES)

    assert content.lines == ('F2', 'U1', 'G0')


def test_resources_mode_can_use_long_names() -> None:
    province = make_province(resources=Resources(supply=2, fuel=1, goods=0))

    content = province_content(province, MapMode.RESOURCES, short=False)

    assert content.lines == ('supply 2', 'fuel 1', 'goods 0')


def test_control_mode_uses_owner_override() -> None:
    province = make_province(controlled_by='old-owner')

    content = province_content(province, MapMode.CONTROL, owner='new-owner')

    assert content.lines == ('new-owner',)


def test_control_mode_falls_back_to_controlled_by() -> None:
    province = make_province(controlled_by='ash')

    content = province_content(province, MapMode.CONTROL)

    assert content.lines == ('ash',)


def test_control_mode_shows_placeholder_for_unowned_hex() -> None:
    content = province_content(make_province(), MapMode.CONTROL)

    assert content.lines == ('?',)


def test_special_mode_shows_building() -> None:
    province = make_province(building='tower')

    content = province_content(province, MapMode.SPECIAL)

    assert content.lines == ('tower',)


def test_special_mode_does_not_reveal_hidden_tag() -> None:
    province = make_province(
        terrain=Terrain.RUINS,
        hidden_tag='mass_grave',
    )

    content = province_content(province, MapMode.SPECIAL)

    assert content.lines == ('?',)
    assert 'mass_grave' not in content.lines


def test_content_border_is_visible() -> None:
    content = province_content(make_province(), MapMode.TERRAIN)

    assert content.border.sym != ' '


def test_province_content_does_not_mutate_province() -> None:
    province = make_province(
        resources=Resources(supply=2, fuel=1, goods=0),
        controlled_by='ash',
        building='tower',
        hidden_tag='mass_grave',
    )
    before = deepcopy(province)

    province_content(province, MapMode.RESOURCES)

    assert province == before


def test_unknown_mode_raises_value_error() -> None:
    with pytest.raises(ValueError, match='mode'):
        province_content(make_province(), cast(MapMode, 'unknown'))
