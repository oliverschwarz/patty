"""Command-line entry point for patty."""

import argparse
import sys
from pathlib import Path

from patty import __version__
from patty.generator import generate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="patty",
        description="Render a static podcast website from an RSS feed.",
    )
    parser.add_argument("feed", help="Path to the RSS feed file")
    parser.add_argument(
        "-o",
        "--output",
        default="./output",
        help="Output directory (default: ./output)",
    )
    parser.add_argument(
        "--input-dir",
        default=None,
        help="Directory holding the audio files (default: the feed's directory)",
    )
    parser.add_argument(
        "-v", "--version", action="version", version=f"patty {__version__}"
    )
    args = parser.parse_args(argv)

    feed_path = Path(args.feed)
    if not feed_path.is_file():
        print(f"error: feed not found: {feed_path}", file=sys.stderr)
        return 1

    generate(feed_path, args.output, args.input_dir)
    print(f"Site written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
