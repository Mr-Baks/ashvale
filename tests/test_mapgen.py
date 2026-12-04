from collections import deque
from itertools import combinations
from random import Random

import pytest

from core.mapgen import MapConfig, generate_map
from core.models import Terrain

PLAYERS = (2, 3, 4)
SEEDS = range(20)

SPECIAL_TERRAINS = {
    Terrain.HOT_SPRING,
    Terrain.PASS,
    Terrain.RUINS,
    Terrain.MINE,
    Terrain.GRANARY,
    Terrain.TOWER,
}


@pytest.fixture(params=PLAYERS)
def players(request: pytest.FixtureRequest) -> int:
    return request.param


@pytest.fixture(params=SEEDS)
def seed(request: pytest.FixtureRequest) -> int:
    return request.param


@pytest.fixture
def generated(players: int, seed: int):
    return generate_map(MapConfig(players), Random(seed), seed)


def map_signature(generated) -> tuple:
    world = generated.world
    provinces = tuple(
        (
            province.id,
            province.terrain,
            province.resources.supply,
            province.resources.fuel,
            province.resources.goods,
            province.building,
            province.hidden_tag,
        )
        for province in sorted(world.provinces.values(), key=lambda item: item.id)
    )
    return generated.seed, tuple(generated.houses_ids), provinces


def resource_types_near(world, home_id: str) -> tuple[set[str], int]:
    types: set[str] = set()
    cells = 0

    for province in world.provinces.values():
        distance = world.hex_map.distance(home_id, province.id)
        if not 1 <= distance <= 2:
            continue

        resources = province.resources
        if resources.supply or resources.fuel or resources.goods:
            cells += 1
        if resources.supply:
            types.add('supply')
        if resources.fuel:
            types.add('fuel')
        if resources.goods:
            types.add('goods')

    return types, cells


def test_map_has_expected_size_and_unique_cells(generated):
    world = generated.world
    expected_size = 7 + 3 * len(generated.houses_ids)

    assert len(world.provinces) == expected_size
    assert len(set(world.provinces)) == expected_size
    assert all(province.id == province.coords.id for province in world.provinces.values())


def test_map_is_connected(generated):
    world = generated.world
    start = next(iter(sorted(world.provinces)))
    seen = {start}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbour in world.hex_map.get_neighbours(current):
            if neighbour.id not in seen:
                seen.add(neighbour.id)
                queue.append(neighbour.id)

    assert seen == set(world.provinces)


def test_house_count_and_spacing(generated, players: int):
    world = generated.world
    houses = generated.houses_ids

    assert len(houses) == players
    assert len(set(houses)) == players
    assert all(world.get(house_id) is not None for house_id in houses)

    for first, second in combinations(houses, 2):
        assert world.hex_map.distance(first, second) >= 3


def test_each_house_has_two_resource_types_nearby(generated):
    world = generated.world

    for house_id in generated.houses_ids:
        types, cells = resource_types_near(world, house_id)
        assert cells >= 2, f'{house_id} has only {cells} resource cells nearby'
        assert len(types) >= 2, f'{house_id} has only resource types: {types}'


def test_required_special_sites_exist(generated):
    terrains = {province.terrain for province in generated.world.provinces.values()}

    assert Terrain.HOT_SPRING in terrains
    assert Terrain.PASS in terrains


def test_map_has_at_least_four_hidden_tags(generated):
    tags = [
        province.hidden_tag
        for province in generated.world.provinces.values()
        if province.hidden_tag is not None
    ]

    assert len(tags) >= 4
    assert len(set(tags)) == len(tags)


def test_homes_are_not_on_special_sites(generated):
    world = generated.world

    for house_id in generated.houses_ids:
        province = world.get(house_id)
        assert province is not None
        assert province.terrain not in SPECIAL_TERRAINS
        assert province.building is None


def test_same_seed_produces_same_map(players: int, seed: int):
    first = generate_map(MapConfig(players), Random(seed), seed)
    second = generate_map(MapConfig(players), Random(seed), seed)

    assert map_signature(first) == map_signature(second)


@pytest.mark.parametrize('players', PLAYERS)
def test_different_seeds_produce_different_maps(players: int):
    first = generate_map(MapConfig(players), Random(0), 0)
    second = generate_map(MapConfig(players), Random(1), 1)

    assert map_signature(first) != map_signature(second)


def test_generated_map_stores_seed(players: int, seed: int):
    generated = generate_map(MapConfig(players), Random(seed), seed)

    assert generated.seed == seed


@pytest.mark.parametrize('players', (1, 5))
def test_invalid_player_count_is_rejected(players: int):
    with pytest.raises(ValueError, match='[Pp]layers'):
        generate_map(MapConfig(players), Random(0), 0)
