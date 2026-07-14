import shutil
from pathlib import Path

import pytest

from patty.generator import generate

FIXTURE = Path(__file__).parent / "fixtures" / "sample_feed.xml"


@pytest.fixture
def input_dir(tmp_path):
    d = tmp_path / "in"
    d.mkdir()
    shutil.copy(FIXTURE, d / "feed.xml")
    (d / "ep1.mp3").write_bytes(b"fake audio 1")
    (d / "ep2.mp3").write_bytes(b"fake audio 2")
    return d


def test_writes_index_with_show_and_episode_titles(input_dir, tmp_path):
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    html = (out / "index.html").read_text(encoding="utf-8")
    assert "The Sample Cast" in html
    assert "Episode Two: The Sequel" in html
    assert "Episode One: The Beginning" in html


def test_each_episode_has_a_play_link_to_its_audio(input_dir, tmp_path):
    """Baseline (no-JS) control: a real link to the mp3 per episode."""
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    html = (out / "index.html").read_text(encoding="utf-8")
    assert 'class="episode-play"' in html
    assert 'href="ep2.mp3"' in html
    assert 'href="ep1.mp3"' in html


def test_index_has_persistent_player_bar_and_script(input_dir, tmp_path):
    """Enhancement hooks: the shared player region and the script tag."""
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    html = (out / "index.html").read_text(encoding="utf-8")
    assert 'id="player"' in html
    assert 'id="audio"' in html
    assert 'id="player-seek"' in html
    assert '<script src="player.js"></script>' in html


def test_copies_player_js(input_dir, tmp_path):
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    assert (out / "player.js").exists()


def test_no_per_episode_native_audio_controls(input_dir, tmp_path):
    """The old per-episode <audio controls> is gone; only the shared bar remains."""
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    html = (out / "index.html").read_text(encoding="utf-8")
    assert "episode-audio" not in html
    assert "controls" not in html


def test_copies_audio_files(input_dir, tmp_path):
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    assert (out / "ep1.mp3").read_bytes() == b"fake audio 1"
    assert (out / "ep2.mp3").read_bytes() == b"fake audio 2"


def test_copies_feed_and_writes_stylesheet(input_dir, tmp_path):
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    assert (out / "feed.xml").read_text(encoding="utf-8").startswith("<?xml")
    assert (out / "style.css").exists()
