import math

import pytest

from core.models import HexCoords
from core.render.camera import Camera
from core.render.renderer import (
    Cell,
    PlainPresenter,
    Renderer,
    ScreenBuffer,
    TerminalBuffer,
)


def make_renderer(
    center: HexCoords | None = None,
    width: int = 41,
    height: int = 21,
    zoom: float = 1.0,
    base_hex_radius: float = 6.0,
) -> Renderer:
    if center is None:
        center = HexCoords(0, 0)

    camera = Camera(center, width, height, zoom=zoom)
    return Renderer(camera, base_hex_radius=base_hex_radius)


def symbols(buffer: ScreenBuffer) -> list[list[str]]:
    return [[cell.sym for cell in row] for row in buffer.buffer]


def test_screen_buffer_starts_with_background() -> None:
    screen = ScreenBuffer(3, 2)

    assert screen.w == 3
    assert screen.h == 2
    assert symbols(screen) == [
        [" ", " ", " "],
        [" ", " ", " "],
    ]


def test_screen_buffer_put_and_clip() -> None:
    screen = ScreenBuffer(3, 2)

    screen.put(Cell("#"), 1, 1)
    screen.put(Cell("!"), -1, 0)
    screen.put(Cell("!"), 3, 0)
    screen.put(Cell("!"), 0, 2)

    assert symbols(screen) == [
        [" ", " ", " "],
        [" ", "#", " "],
    ]


def test_screen_buffer_clear_resets_cells() -> None:
    screen = ScreenBuffer(2, 2)
    screen.put(Cell("#"), 0, 0)

    screen.clear()

    assert symbols(screen) == [
        [" ", " "],
        [" ", " "],
    ]


def test_draw_line_horizontal() -> None:
    renderer = make_renderer(width=10, height=5)

    renderer.draw_line(1, 2, 4, 2, Cell("#"))

    assert symbols(renderer.buffer)[2][1:5] == ["#", "#", "#", "#"]


def test_draw_line_vertical() -> None:
    renderer = make_renderer(width=10, height=5)

    renderer.draw_line(2, 1, 2, 3, Cell("#"))

    assert symbols(renderer.buffer)[1:4][0][2] == "#"
    assert [row[2] for row in symbols(renderer.buffer)[1:4]] == ["#", "#", "#"]


def test_draw_line_reverse_diagonal() -> None:
    renderer = make_renderer(width=10, height=10)

    renderer.draw_line(4, 4, 1, 1, Cell("#"))

    grid = symbols(renderer.buffer)
    assert [grid[i][i] for i in range(1, 5)] == ["#", "#", "#", "#"]


def test_draw_line_single_point() -> None:
    renderer = make_renderer(width=5, height=5)

    renderer.draw_line(2, 2, 2, 2, Cell("#"))

    assert symbols(renderer.buffer)[2][2] == "#"


def test_hex_to_pixel_origin_and_neighbour() -> None:
    assert Renderer.hex_to_pixel(HexCoords(0, 0), 2) == (0.0, 0.0)

    x, y = Renderer.hex_to_pixel(HexCoords(1, 0), 2)
    assert x == pytest.approx(3.0)
    assert y == pytest.approx(math.sqrt(3))


def test_hex_center_is_viewport_center_for_camera_coords() -> None:
    renderer = make_renderer(center=HexCoords(0, 0))

    assert renderer.hex_center(HexCoords(0, 0)) == (20, 10)


def test_hex_center_uses_camera_position() -> None:
    renderer = make_renderer(center=HexCoords(1, 0))

    assert renderer.hex_center(HexCoords(1, 0)) == (20, 10)


def test_hex_center_applies_zoom_once() -> None:
    renderer = make_renderer(
        center=HexCoords(0, 0),
        zoom=2.0,
        base_hex_radius=6.0,
    )

    x, y = renderer.hex_center(HexCoords(1, 0))

    assert x == 38
    assert y == 16


def test_hex_points_are_aspect_compressed() -> None:
    renderer = make_renderer()
    points = renderer.hex_points(HexCoords(0, 0), 6)

    xs = [point[0] for point in points]
    ys = [point[1] for point in points]

    assert len(points) == 6
    assert max(xs) - min(xs) > max(ys) - min(ys)


def test_draw_hex_draws_edges_around_center() -> None:
    renderer = make_renderer()
    renderer.draw_hex(HexCoords(0, 0), 6, Cell("#"))

    positions = [
        (x, y)
        for y, row in enumerate(renderer.buffer.buffer)
        for x, cell in enumerate(row)
        if cell.sym == "#"
    ]

    xs = [position[0] for position in positions]
    ys = [position[1] for position in positions]

    assert len(positions) > 10
    assert min(xs) < 20 < max(xs)
    assert min(ys) < 10 < max(ys)


def test_plain_presenter_joins_lines() -> None:
    screen = ScreenBuffer(3, 2)
    screen.put(Cell("#", fg=(255, 0, 0)), 1, 0)

    text = PlainPresenter().encode(screen).to_str()

    assert text == " # \n   "


def test_terminal_buffer_to_str() -> None:
    buffer = TerminalBuffer(("first", "second"))

    assert buffer.to_str() == "first\nsecond"
