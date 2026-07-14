#!/usr/bin/env python3
"""Generate a synthetic podcast feed + one shared audio file to stress-test patty.

Dev-only utility — NOT part of the shipped ``patty`` CLI. It produces a podcast *input*
directory (``feed.xml`` + ``episode.mp3``) with many generated episodes, all pointing
at a single real audio file, so patty's rendering and player scale to hundreds of rows.

    python tools/make_demo_feed.py <out_dir> --source-mp3 <path> [--count N] [--seed S]

All variation is driven by a seeded RNG, so the same arguments produce the same feed.
"""

import argparse
import random
import shutil
from datetime import date, datetime, time, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

DEFAULT_COUNT = 120
DEFAULT_SEED = 42

_CHANNEL_TITLE = "Demo Cast — Mass Migration Test"
_CHANNEL_LINK = "https://demo.example.com"
_CHANNEL_DESC = "A generated demo podcast for stress-testing patty at scale."
_CHANNEL_AUTHOR = "Patty Demo Generator"

_TITLE_TOPICS = [
    "Getting Started",
    "The Toolbox",
    "Prompting Basics",
    "Model Evaluation",
    "AI at Work",
    "Hype vs Reality",
    "Privacy Matters",
    "Automation Wins",
    "Listener Questions",
    "Behind the Scenes",
]

_OPENERS = [
    "In this episode",
    "This week",
    "Today",
    "On the show",
    "This time",
    "Fresh from the studio",
    "Back again",
    "Straight to it",
]

_VERBS = [
    "we explore",
    "we dig into",
    "we unpack",
    "we break down",
    "we get into",
    "we tackle",
    "we walk through",
    "we demystify",
]

_TOPICS = [
    "the basics of prompt design",
    "practical AI tooling",
    "a thorny listener question",
    "what changed this month",
    "model evaluation",
    "AI in day-to-day work",
    "the hype versus the reality",
    "building an internal assistant",
    "data privacy trade-offs",
    "where automation actually helps",
]

_TAILS = [
    "",
    " — with a short demo",
    ", and what it means for teams",
    " before wrapping up with takeaways",
    ", plus a quick tip",
    "",
]


def build_description(rng: random.Random) -> str:
    """One sentence from small pools; ~30 fragments give thousands of variants."""
    base = f"{rng.choice(_OPENERS)} {rng.choice(_VERBS)} {rng.choice(_TOPICS)}"
    return base + rng.choice(_TAILS) + "."


def _format_duration(seconds: int) -> str:
    hrs, rem = divmod(seconds, 3600)
    mins, secs = divmod(rem, 60)
    if hrs:
        return f"{hrs}:{mins:02d}:{secs:02d}"
    return f"{mins}:{secs:02d}"


def _build_item(n: int, pub: datetime, rng: random.Random, audio_filename: str) -> str:
    title = f"Episode {n}: {rng.choice(_TITLE_TOPICS)}"
    description = build_description(rng)
    duration = _format_duration(rng.randint(15 * 60, 75 * 60))
    url = f"{_CHANNEL_LINK}/{audio_filename}"
    enclosure = f'<enclosure url="{url}" length="27898471" type="audio/mpeg"/>'
    return (
        "    <item>\n"
        f"      <title>{escape(title)}</title>\n"
        f"      <description>{escape(description)}</description>\n"
        f"      <pubDate>{format_datetime(pub)}</pubDate>\n"
        f"      {enclosure}\n"
        f"      <itunes:duration>{duration}</itunes:duration>\n"
        f"      <itunes:episode>{n}</itunes:episode>\n"
        f'      <guid isPermaLink="false">demo-episode-{n}</guid>\n'
        "    </item>"
    )


def build_feed(
    count: int,
    *,
    seed: int = DEFAULT_SEED,
    newest_date: date | None = None,
    audio_filename: str = "episode.mp3",
) -> str:
    """Return an RSS 2.0 + itunes feed string with ``count`` generated episodes.

    Episode numbers run 1..count (highest = newest). ``newest_date`` (default today)
    anchors the most recent episode; earlier episodes step back one week each.
    """
    rng = random.Random(seed)
    newest = newest_date or date.today()

    items = []
    for n in range(count, 0, -1):  # newest first
        pub = datetime.combine(
            newest - timedelta(weeks=count - n), time(9, 0), timezone.utc
        )
        items.append(_build_item(n, pub, rng, audio_filename))

    header = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" '
        'xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd">\n'
        "  <channel>\n"
        f"    <title>{escape(_CHANNEL_TITLE)}</title>\n"
        f"    <link>{_CHANNEL_LINK}</link>\n"
        f"    <description>{escape(_CHANNEL_DESC)}</description>\n"
        "    <language>en</language>\n"
        f"    <itunes:author>{escape(_CHANNEL_AUTHOR)}</itunes:author>\n"
        '    <itunes:image href="https://demo.example.com/cover.jpg"/>\n'
    )
    footer = "  </channel>\n</rss>\n"
    return header + "\n".join(items) + "\n" + footer


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Generate a demo podcast feed + shared audio file for patty."
    )
    parser.add_argument("output_dir", type=Path, help="Where to write the demo dir")
    parser.add_argument(
        "--source-mp3",
        type=Path,
        required=True,
        help="Real mp3 to copy in once as episode.mp3",
    )
    parser.add_argument("--count", type=int, default=DEFAULT_COUNT, help="Episodes")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED, help="RNG seed")
    args = parser.parse_args(argv)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(args.source_mp3, args.output_dir / "episode.mp3")
    feed = build_feed(args.count, seed=args.seed)
    (args.output_dir / "feed.xml").write_text(feed, encoding="utf-8")
    print(
        f"Wrote {args.count} episodes to {args.output_dir / 'feed.xml'} "
        f"(audio: episode.mp3)"
    )


if __name__ == "__main__":
    main()
