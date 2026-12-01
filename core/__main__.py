"""Command-line entry point for the Ashvale core."""

import argparse

from core import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ashvale", description="Ashvale game core")
    parser.add_argument("--seed", type=int, default=1, help="master RNG seed")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(f"ashvale {__version__}")
    print(f"seed: {args.seed}")
    print("state: empty (model not implemented yet)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
