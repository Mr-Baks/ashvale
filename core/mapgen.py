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
    max_house_resources_cells: int = 2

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
    required_special_places: tuple[Terrain, ...] = (
        Terrain.HOT_SPRING,
        Terrain.PASS,
    )
    special_places: tuple[Terrain, ...] = (
        Terrain.GRANARY,
        Terrain.HOT_SPRING,
        Terrain.MINE,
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


def random_resources(rng: Random, config: MapConfig, cell_resources_min: int | None = None, cell_resources_max: int | None = None, resources_amount_max: int | None = None, resources_amount_min: int | None = None) -> Resources:
    cell_resources_min = cell_resources_min or config.cell_resources_min
    cell_resources_max = cell_resources_max or config.cell_resources_max
    resources_amount_min = resources_amount_min or config.cell_resources_amount_min
    resources_amount_max = resources_amount_max or config.cell_resources_amount_max

    resources = {
        'supply': 0,
        'fuel': 0,
        'goods': 0,
    }
    max_kinds = min(cell_resources_max, len(resources))
    if max_kinds < config.cell_resources_min:
        return Resources()

    count = rng.randint(cell_resources_min, max_kinds)
    for resource in rng.sample(sorted(resources), count):
        resources[resource] = rng.randint(resources_amount_min, resources_amount_max)

    return Resources(
        supply=resources['supply'],
        fuel=resources['fuel'],
        goods=resources['goods'],
    )


def generate_map(config: MapConfig, rng: Random, seed: int = 0) -> GeneratedMap:
    if not 2 <= config.players <= 4:
        raise ValueError('Players must be between 2 and 4')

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
        raise ValueError('Map center is missing')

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
    available_cells = set(hex_map.hexes.values())

    order = sorted(hex_map.hexes.values(), key=lambda item: item.id)
    rng.shuffle(order)
    order.sort(key=lambda item: hex_map.distance(center.id, item.id), reverse=True)

    homes: list[HexCoords] = []

    def place_home() -> bool:
        if len(homes) == config.players:
            return True

        for cell in order:
            if cell in homes:
                continue
            if any(hex_map.distance(cell.id, home.id) < config.min_houses_distance + 1 for home in homes):
                continue

            homes.append(cell)
            if place_home():
                return True
            homes.pop()

        return False

    if not place_home():
        raise ValueError('Not enough cells for houses')

    generated_map.houses_ids = [home.id for home in homes]

    for house in homes:
        available_cells.discard(house)

    for house in homes:
        house_neighbours = hex_map.get_neighbours(house.id, radius=config.resources_near_house)
        candidates = [cell for cell in house_neighbours if cell in available_cells]
        max_resources = min(config.max_house_resources_cells, len(candidates))
        if max_resources >= config.min_house_resources_cells:
            count = rng.randint(config.min_house_resources_cells, max_resources)

            for cell in rng.sample(candidates, count):
                _province(generated_map.world, cell).resources = random_resources(rng, config, cell_resources_min=2, resources_amount_min=2)
                available_cells.discard(cell)

    available = sorted(available_cells, key=lambda item: item.id)
    special_count = min(len(config.special_places), len(available))
    for cell, terrain in zip(rng.sample(available, special_count), config.required_special_places):
        _province(generated_map.world, cell).terrain = terrain.value
        available_cells.discard(cell)

    available = sorted(available_cells, key=lambda item: item.id)
    tag_count = min(len(config.hidden_tags), len(available))
    for cell, tag in zip(rng.sample(available, tag_count), config.hidden_tags):
        _province(generated_map.world, cell).hidden_tag = tag
        available_cells.discard(cell)

    available = sorted(available_cells, key=lambda item: item.id)
    special_count = min(len(config.special_places), len(available))
    for cell, terrain in zip(rng.sample(available, special_count), config.special_places):
        _province(generated_map.world, cell).terrain = terrain.value
        available_cells.discard(cell)

    available = sorted(available_cells, key=lambda item: item.id)
    resource_count = int(config.world_resource_cells_percentage * len(available))
    for cell in rng.sample(available, resource_count):
        _province(generated_map.world, cell).resources = random_resources(rng, config)

    return generated_map
