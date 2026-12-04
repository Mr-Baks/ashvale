"""Command-line entry point for the Ashvale core."""

import argparse
from random import Random

from core import __version__
from core.mapgen import MapConfig, generate_map
from core.models import HexCoords
from core.render.camera import Camera
from core.render.content import MapMode
from core.render.map_view import MapView
from core.render.renderer import PlainPresenter, Renderer


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog='ashvale', description='Ashvale game core')
    parser.add_argument('command', nargs='?', choices=('map',), help='command to run')
    parser.add_argument('--seed', type=int, default=1, help='master RNG seed')
    parser.add_argument('--players', type=int, choices=(2, 3, 4), default=4, help='number of players')
    parser.add_argument(
        '--mode',
        type=MapMode,
        choices=tuple(MapMode),
        default=MapMode.TERRAIN,
        help='map information mode',
    )
    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    return parser


def print_map(seed: int, players: int, mode: MapMode) -> None:
    generated = generate_map(MapConfig(players=players), Random(seed), seed)
    camera = Camera(HexCoords(0, 0), viewport_w=80, viewport_h=30)
    renderer = Renderer(camera, base_hex_radius=7, hex_inset=2)
    MapView(renderer, mode).draw(generated.world.provinces.values())
    print(PlainPresenter().encode(renderer.buffer).to_str())


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == 'map':
        print_map(args.seed, args.players, args.mode)
        return 0

    print(f'ashvale {__version__}')
    print(f'seed: {args.seed}')
    print('state: empty (model not implemented yet)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
