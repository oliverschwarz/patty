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


def test_index_has_native_audio_players(input_dir, tmp_path):
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    html = (out / "index.html").read_text(encoding="utf-8")
    assert "<audio" in html
    assert "controls" in html
    assert 'src="ep2.mp3"' in html


def test_output_has_no_javascript(input_dir, tmp_path):
    out = tmp_path / "out"
    generate(input_dir / "feed.xml", out)

    html = (out / "index.html").read_text(encoding="utf-8")
    assert "<script" not in html.lower()
    assert not (out / "player.js").exists()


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
