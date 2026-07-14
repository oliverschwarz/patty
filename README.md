# Patty

Patty turns a podcast **RSS feed** into a simple, self-contained **static website**.
Point it at the feed you exported from a hosting portal (Podigee, Spotify, a self-hosted
WordPress, …) plus your episode audio files, and Patty renders an `index.html`, a
stylesheet, and copies of your audio and feed into an output folder — ready to upload to
any plain web server. No CMS, no database. A tiny script powers the audio player — and the
page works without it too: every episode links directly to its audio file.

It is the mirror image of [Richard](../richard), which builds a site (and feed) from the
ID3 tags in MP3 files. Patty starts from the feed instead.

## Requirements

- Python 3.10 or higher

## Installation

Always use a virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

## Usage

Put your exported RSS feed and its episode audio files in one directory:

```
my-podcast/
├── feed.xml
├── ep1.mp3
└── ep2.mp3
```

Then run:

```bash
patty my-podcast/feed.xml -o ./output
```

This writes a self-contained static site to `./output/`:

- `index.html` — the podcast page (episodes newest-first; click any episode to play it in a
  persistent player bar, with a plain audio link as a no-JavaScript fallback)
- `style.css` — styles (retro palette, automatic light/dark)
- `player.js` — the progressive-enhancement script for the player
- `feed.xml` — a copy of your feed, still served for podcast apps
- your audio files, copied over

Open `output/index.html` in a browser, or upload the whole folder to any server.

### What Patty reads from the feed

Patty relies on well-established, widely-supported feed elements — core RSS 2.0 plus the
`itunes:` namespace:

| Shows | From |
|-------|------|
| Title, description, link, language | `<title>`, `<description>`, `<link>`, `<language>` |
| Author | `<itunes:author>` |
| Cover image | `<itunes:image>`, falling back to `<image><url>` |

| Episodes | From |
|----------|------|
| Title, date, description | `<title>`, `<pubDate>`, `<description>` |
| Duration | `<itunes:duration>` |
| Episode number | `<itunes:episode>` |
| Audio | `<enclosure>` (copied from the input directory when present) |

### CLI options

```
patty <feed> [options]

positional arguments:
  feed                 Path to the RSS feed file

options:
  -o, --output DIR     Output directory (default: ./output)
  --input-dir DIR      Directory holding the audio files (default: the feed's directory)
  -v, --version        Show version and exit
  -h, --help           Show help and exit
```

## Development

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e ".[dev]"

pytest                      # run tests
ruff check src/ tests/      # lint
ruff format src/ tests/     # format
```

## License

MIT
