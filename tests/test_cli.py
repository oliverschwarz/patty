import shutil
from pathlib import Path

import pytest

from patty.cli import main

FIXTURE = Path(__file__).parent / "fixtures" / "sample_feed.xml"


@pytest.fixture
def input_dir(tmp_path):
    d = tmp_path / "in"
    d.mkdir()
    shutil.copy(FIXTURE, d / "feed.xml")
    (d / "ep1.mp3").write_bytes(b"a")
    (d / "ep2.mp3").write_bytes(b"b")
    return d


def test_cli_generates_site(input_dir, tmp_path):
    out = tmp_path / "out"

    exit_code = main([str(input_dir / "feed.xml"), "-o", str(out)])

    assert exit_code == 0
    assert (out / "index.html").exists()
    assert (out / "ep1.mp3").exists()


def test_cli_errors_on_missing_feed(tmp_path):
    exit_code = main([str(tmp_path / "nope.xml"), "-o", str(tmp_path / "out")])

    assert exit_code != 0
