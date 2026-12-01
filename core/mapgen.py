from dataclasses import dataclass
from random import Random

from core.hexmap import HexMap, WorldMap
from core.models import HexCoords, Province, Resources, Terrain


@dataclass
class MapConfig:
    players: int

    resources_near_house: int = 2
    cell_resources_min: int = 1
    cell_resources_max: int = 3
    cell_resources_amount_min: int = 0
    cell_resources_amount_max: int = 3
    world_resource_cells_percentage: float = 0.35

    lowland_latitude_threshold: float = -0.5
    forest_latitude_threshold: float = 1.8

    min_houses_distance: int = 2
    min_house_resources_cells: int = 2
    max_house_resources_cells: int = 4

    hidden_tags: tuple[str, ...] = (
        'signal',
        'buried_cache',
        'mass_grave',
        'old_road',
        'shrine',
        'wreck',
        'frozen_lake',
        'deserter_camp',
        'plague_pit',
        'cult',
    )
    special_places: tuple[Terrain, ...] = (
        Terrain.GRANARY,
        Terrain.HOT_SPRING,
        Terrain.HOT_SPRING,
        Terrain.MINE,
        Terrain.PASS,
        Terrain.TOWER,
        Terrain.RUINS,
    )

    radius: int | None = None


@dataclass
class GeneratedMap:
    world: WorldMap
    houses_ids: list[str]
    seed: int


def hex_disk(radius: int) -> list[tuple[int, int]]:
    cells = []

    for q in range(-radius, radius + 1):
        r_min = max(-radius, -q - radius)
        r_max = min(radius, -q + radius)

        for r in range(r_min, r_max + 1):
            cells.append((q, r))

    return cells


def _radius_for(hex_count: int) -> int:
    radius = 0
    while len(hex_disk(radius)) < hex_count:
        radius += 1
    return radius


def _province(world: WorldMap, coords: HexCoords) -> Province:
    province = world.get(coords.id)
    if province is None:
        raise ValueError(f'Province {coords.id} does not exist')
    return province


def random_resources(rng: Random, config: MapConfig) -> Resources:
    resources = {
        'food': 0,
        'fuel': 0,
        'goods': 0,
    }
    max_kinds = min(config.cell_resources_max, len(resources))
    if max_kinds < config.cell_resources_min:
        return Resources()

    count = rng.randint(config.cell_resources_min, max_kinds)
    for resource in rng.sample(sorted(resources), count):
        resources[resource] = rng.randint(
            config.cell_resources_amount_min,
            config.cell_resources_amount_max,
        )

    return Resources(
        food=resources['food'],
        fuel=resources['fuel'],
        goods=resources['goods'],
    )


def generate_map(config: MapConfig, rng: Random, seed: int = 0) -> GeneratedMap:
    if not 2 <= config.players <= 4:
        raise ValueError('players must be between 2 and 4')

    hex_count = 7 + 3 * config.players
    radius = config.radius if config.radius is not None else _radius_for(hex_count)
    disk = hex_disk(radius)

    out_ring = [cell for cell in disk if max(abs(cell[0]), abs(cell[1]), abs(cell[0] + cell[1])) == radius]

    for _ in range(len(disk) - hex_count):
        point = rng.choice(out_ring)
        out_ring.remove(point)
        disk.remove(point)

    hex_map = HexMap(*disk)
    center = hex_map[0, 0]
    if center is None:
        raise ValueError('map center is missing')

    provinces = []
    for cell in sorted(hex_map.hexes.values(), key=lambda item: item.id):
        latitude = rng.gauss(0, 1) + rng.uniform(0, 0.15) * hex_map.distance(center.id, cell.id)

        if latitude < config.lowland_latitude_threshold:
            terrain = rng.choice((Terrain.MARSH, Terrain.LOWLAND))
        elif latitude < config.forest_latitude_threshold:
            terrain = Terrain.FOREST
        else:
            terrain = Terrain.RIDGE

        provinces.append(Province(cell.id, cell, terrain))

    generated_map = GeneratedMap(WorldMap(provinces), [], seed)
    available_homes = set(hex_map.hexes.values())
    available_cells = set(available_homes)

    for _ in range(config.players):
        if not available_homes:
            raise ValueError('not enough cells for houses')

        house = rng.choice(sorted(available_homes, key=lambda item: item.id))
        house_neighbours = hex_map.get_neighbours(house.id, radius=config.min_houses_distance)
        available_cells.discard(house)
        available_homes.discard(house)
        generated_map.houses_ids.append(house.id)

        for cell in house_neighbours:
            available_homes.discard(cell)

        candidates = [cell for cell in house_neighbours if cell in available_cells]
        max_resources = min(config.max_house_resources_cells, len(candidates))
        if max_resources >= config.min_house_resources_cells:
            count = rng.randint(config.min_house_resources_cells, max_resources)

            for cell in rng.sample(candidates, count):
                _province(generated_map.world, cell).resources = random_resources(rng, config)
                available_cells.discard(cell)

    available = sorted(available_cells, key=lambda item: item.id)
    special_count = min(len(config.special_places), len(available))
    for cell, terrain in zip(rng.sample(available, special_count), config.special_places, strict=True):
        _province(generated_map.world, cell).building = terrain.value
        available_cells.discard(cell)

    available = sorted(available_cells, key=lambda item: item.id)
    tag_count = min(len(config.hidden_tags), len(available))
    for cell, tag in zip(rng.sample(available, tag_count), config.hidden_tags, strict=True):
        _province(generated_map.world, cell).hidden_tag = tag
        available_cells.discard(cell)

    available = sorted(available_cells, key=lambda item: item.id)
    resource_count = int(config.world_resource_cells_percentage * len(available))
    for cell in rng.sample(available, resource_count):
        _province(generated_map.world, cell).resources = random_resources(rng, config)

    return generated_map
