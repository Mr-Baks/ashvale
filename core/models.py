from dataclasses import dataclass, field
from enum import StrEnum


NEIGHBOURS: tuple[tuple[int, int], ...] = (
    (1, 0),
    (-1, 0),
    (0, 1),
    (0, -1),
    (1, -1),
    (-1, 1),
)


class Phase(StrEnum):
    DAY = 'day'
    NIGHT = 'night'


class Role(StrEnum):
    WORKER = 'worker'
    GUARD = 'guard'
    SCOUT = 'scout'


class Terrain(StrEnum):
    LOWLAND = 'lowland'
    FOREST = 'forest'
    RIDGE = 'ridge'
    MARSH = 'marsh'
    HOT_SPRING = 'hot_spring'
    PASS = 'pass'
    RUINS = 'ruins'
    MINE = 'mine'
    GRANARY = 'granary'
    TOWER = 'tower'


@dataclass(frozen=True)
class Resources:
    food: int = 0
    fuel: int = 0
    goods: int = 0


@dataclass
class Unit:
    id: str
    name: str
    fraction_id: str
    role: Role
    condition: int = 3
    morale: int = 3
    skill: int = 1
    trait: str | None = None
    location_id: str | None = None
    squad_id: str | None = None


@dataclass
class Squad:
    id: str
    fraction_id: str
    unit_ids: list[str]
    leader_id: str
    location_id: str


@dataclass
class Fraction:
    id: str
    name: str
    archetype: str
    home_id: str
    resources: Resources
    influence: int = 3
    population: int = 4
    unit_ids: list[str] = field(default_factory=list)
    secret_goal: str | None = None
    flags: set[str] = field(default_factory=set)


@dataclass(frozen=True)
class HexCoords:
    q: int
    r: int

    @property
    def c(self) -> int:
        return -self.q - self.r

    @property
    def id(self) -> str:
        return f'{self.q}_{self.r}'

    def is_neighbour(self, q: int, r: int) -> bool:
        return (q - self.q, r - self.r) in NEIGHBOURS


@dataclass
class Province:
    id: str
    coords: HexCoords
    terrain: Terrain
    resources: Resources = field(default_factory=Resources)
    controlled_by: str | None = None
    building: str | None = None
    hidden_tag: str | None = None


@dataclass
class Pact:
    id: str
    kind: str
    fraction_a: str
    fraction_b: str
    expires_day: int


@dataclass
class GameState:
    schema_version: int = 1
    seed: int = 0
    day: int = 1
    phase: Phase = Phase.DAY
    cold: int = 2
    fractions: dict[str, Fraction] = field(default_factory=dict)
    units: dict[str, Unit] = field(default_factory=dict)
    squads: dict[str, Squad] = field(default_factory=dict)
    provinces: dict[str, Province] = field(default_factory=dict)
    treaties: dict[str, Pact] = field(default_factory=dict)
    flags: set[str] = field(default_factory=set)
    log: list[str] = field(default_factory=list)
