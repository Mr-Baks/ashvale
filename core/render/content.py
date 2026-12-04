from dataclasses import dataclass, field
from enum import StrEnum

from core.models import Province, Resources, Terrain
from core.render.canvas import Cell


class MapMode(StrEnum):
    TERRAIN = 'terrain'
    RESOURCES = 'resources'
    CONTROL = 'control'
    SPECIAL = 'special'


@dataclass(frozen=True, slots=True)
class HexContent:
    lines: tuple[str, ...] = ()
    fill: Cell = field(default_factory=Cell)
    border: Cell = field(default_factory=lambda: Cell('·'))
    text: Cell = field(default_factory=Cell)
    align: str = 'center'


RESOURCE_CODE: dict[str, str] = {
    'supply':'S',
    'fuel':'U',
    'goods':'G',
}

TERRAIN_CODE: dict[Terrain, str] = {
    Terrain.FOREST: 'FRS',
    Terrain.LOWLAND: 'LOW',
    Terrain.RIDGE: 'RDG',
    Terrain.MARSH: 'MAR',
    Terrain.HOT_SPRING: 'SPR',
    Terrain.PASS: 'PAS',
    Terrain.RUINS: 'RNS',
    Terrain.MINE: 'MIN',
    Terrain.GRANARY: 'GRN',
    Terrain.TOWER: 'TWR',
}

def terrain_str(terrain: Terrain, short: bool = True) -> str:
    if short:
        return TERRAIN_CODE[terrain]
    return terrain.value


def resource_lines(resources: Resources, short: bool = True) -> tuple[str, ...]:
    if short:
        return tuple(
            f'{code}{getattr(resources, name)}'
            for name, code in RESOURCE_CODE.items()
        )

    return tuple(
        f'{name} {getattr(resources, name)}'
        for name in RESOURCE_CODE
    )


def resources_str(resources: Resources, short: bool = True) -> str:
    separator = ' ' if short else ', '
    return separator.join(resource_lines(resources, short))

def province_content(
    province: Province,
    mode: MapMode,
    owner: str | None = None,
    short: bool = True,
) -> HexContent:
    match mode:
        case MapMode.TERRAIN:
            lines = (terrain_str(province.terrain, short),)
        case MapMode.RESOURCES:
            lines = resource_lines(province.resources, short)
        case MapMode.CONTROL:
            lines = (owner or province.controlled_by or '?',)
        case MapMode.SPECIAL:
            lines = (province.building or '?',)
        case _:
            raise ValueError(f'Unsupported map mode: {mode}')

    return HexContent(lines=lines)
