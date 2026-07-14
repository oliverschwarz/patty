# tools/ — developer utilities

Scripts here are **for developing and testing patty**, not part of the shipped `patty` CLI.
Run them with the project's virtual environment active.

## `make_demo_feed.py` — generate a large demo podcast

Produces a synthetic podcast *input* directory — a `feed.xml` with many generated episodes
plus a single `episode.mp3` — so you can exercise patty's rendering and player at scale
without storing hundreds of real audio files. Every episode points at the one shared audio
file, so all play buttons work while only one file is copied.

Episodes vary by title, sequential number, weekly publication date, duration, and a
one-sentence description. All variation is driven by a seeded RNG, so the same arguments
always produce the same feed (handy for stable tests and diffs).

### Usage

```bash
source venv/bin/activate

python tools/make_demo_feed.py <output_dir> --source-mp3 <path-to-real.mp3> [options]
```

| Argument | Default | Meaning |
|----------|---------|---------|
| `output_dir` | *(required)* | Where the demo directory is written (created if missing) |
| `--source-mp3` | *(required)* | A real mp3, copied in once as `episode.mp3` |
| `--count` | `120` | Number of episodes to generate |
| `--seed` | `42` | RNG seed — same seed ⇒ identical feed |

Keep the output **outside** the repo (see the project README's out-of-repo convention).

### End-to-end: test a "mass migration"

```bash
# 1. generate a 120-episode demo podcast
python tools/make_demo_feed.py ~/dev/patty-project/mega-demo \
    --source-mp3 ~/dev/patty-project/ai-at-testo/s1e01-die-erste-folge.mp3 \
    --count 120

# 2. render it with patty
patty ~/dev/patty-project/mega-demo/feed.xml -o ~/dev/patty-project/mega-demo-site

# 3. open the result
open ~/dev/patty-project/mega-demo-site/index.html
```

You get a self-contained site with 120 episodes, newest first, all playable through the
single persistent player bar.
