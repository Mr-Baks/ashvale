from core.models import HexCoords
from core.render.camera import Camera
from core.render.renderer import Cell, PlainPresenter, Renderer


def main() -> None:
    renderer = Renderer(Camera(HexCoords(0, 0), viewport_w=50, viewport_h=20), base_hex_radius=7)
    neighbours = [
        HexCoords(0, 0),
        HexCoords(0, 1),
        HexCoords(1, 0),
        HexCoords(0, -1),
        HexCoords(1, -1),
        HexCoords(-1, 0),
        HexCoords(-1, 1),
    ]

    for coords in neighbours:
        renderer.draw_hex(coords, radius=6, cell=Cell('#'))

    print(PlainPresenter().encode(renderer.buffer).to_str())


if __name__ == '__main__':
    import core.render.content
