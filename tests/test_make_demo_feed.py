"""Tests for the dev-only demo feed generator (tools/make_demo_feed.py).

tools/ is not a package, so the module is loaded by file path.
"""

import importlib.util
from datetime import date, timedelta
from pathlib import Path

from patty.parser import parse_feed

TOOL_PATH = Path(__file__).parent.parent / "tools" / "make_demo_feed.py"


def _load_tool():
    spec = importlib.util.spec_from_file_location("make_demo_feed", TOOL_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


make_demo_feed = _load_tool()


def test_generates_requested_number_of_sequential_episodes():
    feed = make_demo_feed.build_feed(count=5, seed=1)
    show = parse_feed(feed)

    assert len(show.episodes) == 5
    assert sorted(ep.number for ep in show.episodes) == [1, 2, 3, 4, 5]


def test_episodes_are_one_week_apart_from_the_anchor_date():
    feed = make_demo_feed.build_feed(count=5, seed=1, newest_date=date(2026, 1, 30))
    show = parse_feed(feed)  # sorted newest-first

    assert show.episodes[0].published.date() == date(2026, 1, 30)
    assert show.episodes[0].published - show.episodes[1].published == timedelta(days=7)


def test_output_parses_into_wellformed_episodes():
    feed = make_demo_feed.build_feed(count=5, seed=1, newest_date=date(2026, 1, 30))
    show = parse_feed(feed)

    for ep in show.episodes:
        assert ep.title
        assert ep.description
        assert isinstance(ep.duration, int) and ep.duration > 0
        assert ep.audio_filename == "episode.mp3"


def test_same_seed_and_args_produce_identical_output():
    a = make_demo_feed.build_feed(count=8, seed=42, newest_date=date(2026, 1, 30))
    b = make_demo_feed.build_feed(count=8, seed=42, newest_date=date(2026, 1, 30))

    assert a == b


def test_descriptions_vary_in_content_and_length():
    """Combinatorial pool should not emit the same sentence every time."""
    import random

    rng = random.Random(1)
    sentences = {make_demo_feed.build_description(rng) for _ in range(50)}

    assert len(sentences) > 1
    assert len({len(s) for s in sentences}) > 1
