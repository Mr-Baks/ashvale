from random import Random

from core.__main__ import build_parser, main
from core.mapgen import MapConfig, generate_map
from core.models import HexCoords, Province, Resources, Terrain
from core.render.camera import Camera
from core.render.canvas import Cell
from core.render.content import HexContent, MapMode
from core.render.map_view import MapView
from core.render.renderer import Renderer


class RecordingRenderer:
    def __init__(self) -> None:
        self.entries: list[tuple[HexCoords, HexContent]] = []

    def draw_map(self, entries) -> None:
        self.entries = list(entries)


def symbols(renderer: Renderer) -> list[list[str]]:
    return [[cell.sym for cell in row] for row in renderer.buffer.buffer]


def test_renderer_caches_layouts_by_radius_and_aspect_ratio() -> None:
    renderer = Renderer(Camera(HexCoords(0, 0), 41, 21), base_hex_radius=7)

    radius_six = renderer.layout(6)

    assert renderer.layout(6) is radius_six
    assert renderer.layout(5) is not radius_six

    renderer.camera.aspect_ratio = 0.6

    assert renderer.layout(6) is not radius_six


def test_renderer_draw_map_renders_one_hex() -> None:
    renderer = Renderer(Camera(HexCoords(0, 0), 41, 21), base_hex_radius=7, hex_inset=1)
    content = HexContent(
        lines=('AB',),
        fill=Cell('.'),
        border=Cell('#'),
        text=Cell('T'),
    )

    renderer.draw_map([(HexCoords(0, 0), content)])
    rows = symbols(renderer)

    assert rows[10][14:27] == list('#....AB.....#')
    assert rows[7][17:24] == ['#'] * 7
    assert rows[13][17:24] == ['#'] * 7


def test_map_view_builds_terrain_entries() -> None:
    renderer = RecordingRenderer()
    province = Province('0_0', HexCoords(0, 0), Terrain.FOREST)

    MapView(renderer).draw([province])

    assert len(renderer.entries) == 1
    coords, content = renderer.entries[0]
    assert coords == HexCoords(0, 0)
    assert content.lines == ('FRS',)


def test_map_view_uses_requested_mode() -> None:
    renderer = RecordingRenderer()
    province = Province(
        '0_0',
        HexCoords(0, 0),
        Terrain.FOREST,
        Resources(supply=2),
        controlled_by='red',
    )

    MapView(renderer, MapMode.RESOURCES).draw([province])

    assert renderer.entries[0][1].lines == ('F2', 'U0', 'G0')


def test_cli_parses_map_options() -> None:
    args = build_parser().parse_args(['map', '--seed', '3', '--players', '2', '--mode', 'resources'])

    assert args.command == 'map'
    assert args.seed == 3
    assert args.players == 2
    assert args.mode is MapMode.RESOURCES


def test_cli_renders_map(capsys) -> None:
    result = main(['map', '--seed', '1', '--players', '2'])

    captured = capsys.readouterr()
    assert result == 0
    assert len(captured.out.splitlines()) == 30
    assert 'FRS' in captured.out


def test_seed_one_map_still_generates() -> None:
    generated = generate_map(MapConfig(players=2), Random(1), 1)

    assert generated.seed == 1
    assert len(generated.houses_ids) == 2
