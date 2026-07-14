"""Render a self-contained static podcast site from a feed and its audio files."""

import shutil
from datetime import datetime
from importlib.resources import files
from pathlib import Path

from jinja2 import Environment, PackageLoader, select_autoescape

from patty.models import Show
from patty.parser import parse_feed

# Static assets copied verbatim from the package into the output directory.
STATIC_ASSETS = ("style.css", "player.js")


def generate(
    feed_path: str | Path,
    output_dir: str | Path,
    input_dir: str | Path | None = None,
) -> None:
    """Build the static site into ``output_dir``.

    Audio files referenced by the feed are copied from ``input_dir`` (defaults to
    the feed's own directory) when present.
    """
    feed_path = Path(feed_path)
    output_dir = Path(output_dir)
    input_dir = Path(input_dir) if input_dir else feed_path.parent

    show = parse_feed(feed_path.read_text(encoding="utf-8"))

    output_dir.mkdir(parents=True, exist_ok=True)
    _render_index(show, output_dir)
    _copy_static_assets(output_dir)
    _copy_audio(show, input_dir, output_dir)
    shutil.copy2(feed_path, output_dir / "feed.xml")


def _render_index(show: Show, output_dir: Path) -> None:
    env = Environment(
        loader=PackageLoader("patty", "templates"),
        autoescape=select_autoescape(["html", "xml"]),
    )
    html = env.get_template("index.html").render(
        show=show,
        episodes=show.episodes,
        year=datetime.now().year,
        has_imprint=False,
        has_privacy=False,
    )
    (output_dir / "index.html").write_text(html, encoding="utf-8")


def _copy_static_assets(output_dir: Path) -> None:
    for name in STATIC_ASSETS:
        content = (
            files("patty").joinpath(f"templates/{name}").read_text(encoding="utf-8")
        )
        (output_dir / name).write_text(content, encoding="utf-8")


def _copy_audio(show: Show, input_dir: Path, output_dir: Path) -> None:
    for episode in show.episodes:
        if not episode.audio_filename:
            continue
        source = input_dir / episode.audio_filename
        if source.exists():
            shutil.copy2(source, output_dir / episode.audio_filename)
