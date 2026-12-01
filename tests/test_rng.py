import copy
import pickle
import random

import pytest

from core.rng import RngStreams

# ---------------------------------------------------------------------------
# Basic contract
# ---------------------------------------------------------------------------


def test_same_seed_same_stream_is_reproducible():
    first = RngStreams(123, "map")
    second = RngStreams(123, "map")

    assert [first.map.random() for _ in range(50)] == [
        second.map.random() for _ in range(50)
    ]


def test_different_seeds_give_different_sequences():
    first = RngStreams(1, "map")
    second = RngStreams(2, "map")

    assert [first.map.random() for _ in range(20)] != [
        second.map.random() for _ in range(20)
    ]


def test_streams_are_independent():
    rng = RngStreams(42, "map", "events", "combat")

    expected_events = RngStreams(42, "events").events.random()
    expected_combat = RngStreams(42, "combat").combat.random()

    # Consuming map must not advance events or combat.
    rng.map.random()

    assert rng.events.random() == expected_events
    assert rng.combat.random() == expected_combat


def test_stream_order_does_not_change_sequences():
    first = RngStreams(5, "map", "events", "combat")
    second = RngStreams(5, "combat", "events", "map")

    assert first.map.random() == second.map.random()
    assert first.events.random() == second.events.random()
    assert first.combat.random() == second.combat.random()


def test_streams_are_separate_random_instances():
    rng = RngStreams(7, "map", "events")

    assert isinstance(rng.map, random.Random)
    assert isinstance(rng.events, random.Random)
    assert rng.map is not rng.events


def test_repeated_attribute_access_returns_same_stream():
    rng = RngStreams(7, "map")

    assert rng.map is rng.map


def test_seed_and_stream_names_are_exposed():
    rng = RngStreams(99, "map", "events")

    assert rng.seed == 99
    assert set(rng.streams) == {"map", "events"}


def test_rng_does_not_touch_global_random(monkeypatch):
    def fail():
        raise AssertionError("global random must not be used")

    monkeypatch.setattr(random, "random", fail)

    rng = RngStreams(1, "map")
    value = rng.map.random()

    assert 0.0 <= value < 1.0


# ---------------------------------------------------------------------------
# API errors
# ---------------------------------------------------------------------------


def test_duplicate_stream_names_are_rejected():
    with pytest.raises(ValueError, match="duplicate"):
        RngStreams(1, "map", "map")


def test_unknown_stream_raises_attribute_error():
    rng = RngStreams(1, "map")

    with pytest.raises(AttributeError, match="Unknown RNG stream: events"):
        _ = rng.events


def test_unknown_stream_error_lists_known_streams():
    rng = RngStreams(1, "map", "events")

    with pytest.raises(AttributeError) as exc_info:
        _ = rng.combat

    message = str(exc_info.value)
    assert "map" in message
    assert "events" in message


# ---------------------------------------------------------------------------
# Regression tests for previously failing cases.
# ---------------------------------------------------------------------------


def test_reserved_stream_name_seed_is_rejected():
    with pytest.raises(ValueError, match="reserved"):
        RngStreams(1, "seed")


def test_reserved_stream_name_streams_is_rejected():
    with pytest.raises(ValueError, match="reserved"):
        RngStreams(1, "streams")


def test_dunder_stream_name_is_rejected():
    with pytest.raises(ValueError, match="reserved"):
        RngStreams(1, "__dict__")


def test_deepcopy_preserves_stream_state():
    original = RngStreams(123, "map")
    expected = RngStreams(123, "map")

    clone = copy.deepcopy(original)

    assert clone.seed == 123
    assert clone.map.random() == expected.map.random()


def test_pickle_roundtrip_preserves_stream_state():
    original = RngStreams(123, "map")
    expected = RngStreams(123, "map")

    clone = pickle.loads(pickle.dumps(original))

    assert clone.seed == 123
    assert clone.map.random() == expected.map.random()
