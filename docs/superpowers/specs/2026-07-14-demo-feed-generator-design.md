# Design — Demo feed generator (`tools/make_demo_feed.py`)

**Date:** 2026-07-14
**Status:** Approved (brainstorm) — pending implementation
**Slice:** A dev-only utility that generates a synthetic podcast *input* directory (feed +
one shared audio file) so we can stress-test patty's rendering and player at 100+ episodes.

---

## Motivation

The persistent player (v0.2.0) is designed to scale to hundreds of episodes, but we've only
ever exercised it with 5. We need a way to produce a large, realistic-looking feed without
storing hundreds of real MP3s. The generator reuses a single real audio file across all
episodes so every play button works while only one file is copied.

## Scope

In:
- `tools/make_demo_feed.py` — generate `feed.xml` + one copied `episode.mp3`.
- `tools/README.md` — how to use the generator and run the mass-migration test.
- `tests/test_make_demo_feed.py` — small parser-compatibility + structure tests.

Out (YAGNI):
- Auto-running patty (kept a separate command — single responsibility).
- Per-episode distinct audio files, cover art, or Podcasting 2.0 fields.
- Any change to patty itself.

## Invocation

```bash
python tools/make_demo_feed.py <output_dir> --source-mp3 <path> [--count 120] [--seed 42]
```

- `<output_dir>` — required; created if missing. Meant to live **outside** the repo
  (e.g. `~/dev/patty-project/mega-demo`).
- `--source-mp3` — required; the one real mp3, copied into `<output_dir>/episode.mp3`.
- `--count` — number of episodes, default **120**.
- `--seed` — RNG seed, default **42** (fixed → reproducible output).

## Output

```
<output_dir>/
├── feed.xml        # RSS 2.0 + itunes, <count> items
└── episode.mp3     # the single real file, copied once
```

Every `<item>`'s `<enclosure>` points at `episode.mp3`, so all episodes are playable and
only one file is copied.

## Per-episode content (all seeded-random where noted)

| Field | Value |
|-------|-------|
| `itunes:episode` | 1 … N (sequential) |
| title | `Episode {n}: {topic phrase}` (phrase from a pool) |
| `pubDate` | one week apart; newest = anchor date (default today), walking backward |
| `itunes:duration` | random 15–75 min, formatted `H:MM:SS` / `MM:SS` |
| description | one generated sentence (combinatorial pool, varying length) |
| `guid` | unique per episode |

**Description generation:** combinatorial templating — small pools (openers, verbs, topics,
optional trailing clause) slotted into a sentence frame. ~30 fragments yield thousands of
distinct sentences; length varies with the optional clause and topic length. Every choice
comes from a seeded `random.Random`, so output is reproducible.

## Architecture (for testability)

Pure functions with a thin CLI wrapper, so the logic is importable and unit-testable
without touching the filesystem:

- `build_description(rng) -> str`
- `build_feed(count, *, seed=42, newest_date=None, audio_filename="episode.mp3") -> str`
  (returns the feed XML as a string; `newest_date=None` means "today")
- `main()` — `argparse`, copies the mp3, writes `feed.xml`. Only this touches disk.

`newest_date` is a parameter (not hard-coded to `today()`) precisely so tests can pin it for
fully deterministic output.

## Testing (TDD)

`tests/test_make_demo_feed.py`, importing the module by file path (tools/ is not a package):

1. `build_feed(count=5, seed=1)` produces 5 `<item>`s with sequential episode numbers 1–5.
2. With a pinned `newest_date`, consecutive episodes are exactly 7 days apart.
3. **Parser compatibility (the payoff):** feed the output through patty's own
   `parse_feed()` and assert it yields 5 well-formed `Episode`s (titles, dates, durations,
   audio filename). This locks the generator's output to patty's parser so they can't drift.
4. Same `(count, seed, newest_date)` twice → identical output (reproducibility).

## Docs

`tools/README.md`: what the tool is for, the command, an end-to-end example that generates a
120-episode demo under `~/dev/patty-project/` and renders it with patty, and a note that the
generator is dev-only (not part of the shipped `patty` CLI).

## Definition of Done

`main` stable (all tests pass, ruff clean) · `tools/README.md` written · CHANGELOG note
(dev tooling; no version bump — not part of the public CLI) · SESSION updated · verified by
generating a real 120-episode demo and rendering it with patty.
