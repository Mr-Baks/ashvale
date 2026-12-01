# Ashvale

**A small game of pacts, ash, and memory.**

Ashvale is a local turn-based survival strategy game for 2–4 friends. One evening, one valley, one long winter. The map and most of the story are generated from a seed; the players bring the politics.

> Status: **pre-alpha skeleton**. The rules are written, but there is no playable build yet.

## The idea

A volcanic winter is closing the valley. Four houses can share heat, food, and roads — or take them. Each player controls a house, a handful of named survivors, and a secret goal. The game ends when the cold wins, when someone forces the Last Frost, or when one house takes the valley.

Core ideas:

- **2–4 players, one evening.** The default game is 9 days / 18 turns of 12 hours each.
- **Procedural valley.** Hex map, homes, sites, and hidden event hooks are generated from a seed.
- **Named survivors.** Units are people with condition, morale, skill, a role, and a trait.
- **Squads, not spreadsheets.** A squad of 1–3 units is the unit of command.
- **Winter as pressure.** Cold is a track, not a scripted event. Day and night play differently.
- **No hard-coded story.** Most events are weighted situations with conditions and delayed consequences.
- **Deterministic core.** Seed + orders + choices produce the same result. Saves and replays are possible.

## Current state

Implemented:

- deterministic RNG streams for map, events, and combat (`core/rng.py`);
- tests for reproducibility, stream independence, reserved names, deepcopy, and pickle;
- minimal CLI entry point (`python -m core --seed 1`).

Not implemented yet:

- data model;
- hex map and map generator;
- turn engine, economy, combat, diplomacy;
- event director and chronicle;
- hotseat CLI, SSH server, TUI.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Quick start

```bash
git clone https://github.com/Mr-Baks/ashvale.git
cd ashvale
uv sync
uv run pytest
```

Run the skeleton CLI:

```bash
uv run python -m core --seed 1
```

## Project layout

```text
core/           pure game core: model, RNG, map, turn, events
tests/          unit, golden, determinism, and integration tests
docs/           public rules and design notes
docs/local/     working drafts (not published)
pyproject.toml  project metadata and tooling
```

The core must stay free of networking and terminal code. SSH and TUI are adapters around it.

## Design documents

- [Rules](docs/rules.md) — the current ruleset, with open design choices.
- The Long Winter and the MVP plan are working drafts in `docs/local/` and are not published.

Code, public documentation, and in-game text are written in English. Russian is used for design drafts and may later be added as a localization.

## Roadmap

1. Data model and determinism tests.
2. Hex coordinates and procedural map generation.
3. Economy, cold, and the day/night turn loop.
4. Movement, combat, and diplomacy.
5. Hotseat playtest.
6. Event director, flags, and chronicle.
7. SSH server and TUI.
8. Save, replay, and reconnect.

The first milestone is deliberately boring: a deterministic core that can be tested without a map, a terminal, or a network.

## License

TBD.
