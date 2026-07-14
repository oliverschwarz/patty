# Session Log — patty

Read at the start of every session. Newest entry first.

---

## 2026-07-14 — Brainstorm: usability & distribution (no code)

- Explored making patty easier for non-CLI users. Surveyed distribution options by required
  prerequisite: `.pyz` bundle (just `python3`), `uv run`/`pipx` (one small tool), PyInstaller
  binary (nothing, even Python). Chose the **`.pyz` bundle** as the default path (viable
  because all deps are pure Python) + `pipx` as secondary.
- Went deep on automating it: **decided on Woodpecker CI** (Codeberg's donation-funded shared
  runners; Forgejo Actions confirmed off on the repo, `has_actions:false`). Build pyz on tag →
  checksum → attach to release. Covered the trust story (checksums + minisign; `.pyz` needs no
  paid code-signing cert / dodges macOS Gatekeeper).
- No code written — filed the whole effort under BACKLOG `# Later` →
  "Distribution, packaging & release process" (decompose; needs an ADR shifting `§4`).
- **Next:** shownotes (first content slice, no ADR needed); or pick up the distribution slice.

---

## 2026-07-14 — Cleanup, v0.2.0 release + Slice 3: demo feed generator

- **Cleanup:** moved demo data (`ai-at-testo/`, `output/`) OUTSIDE the repo to
  `~/dev/patty-project/`; tidied `.gitignore` (grouped, added `.DS_Store`); reworked the
  README Usage section to teach the out-of-repo pattern.
- **Released v0.2.0:** pushed `main` + tag `v0.2.0` to Codeberg; confirmed the auto zip /
  tar.gz archives serve (HTTP 200). Formal Release drafted; publishing via the web UI once
  the Releases repo-unit was enabled (Codeberg gotcha: hidden tab = unit disabled).
- **Slice 3 (`tools/make_demo_feed.py`), test-first:** seeded RNG generates N episodes
  (title with number, weekly date, random 15–75 min duration, one combinatorial-pool
  sentence), all `<enclosure>`s pointing at one shared `episode.mp3`. Pure functions
  (`build_feed` / `build_description`) + thin argparse wrapper for testability.
- 5 new tests incl. a **parser-compatibility** test (generator output → patty's own
  `parse_feed`) so the two can't drift. **19 tests green, ruff clean.**
- **Mass-migration test:** generated 120 episodes (0.09 s), rendered with patty (1.4 s,
  almost all of it the single 27 MB mp3 copy), newest-first (Ep. 120 → 1). Verified
  in-browser that the delegated click plays even the last of 120 rows. `tools/README.md`
  documents the workflow. Dev tooling → **no version bump** (logged under CHANGELOG
  `[Unreleased]`).
- **Next:** the cover fix (self-contained invariant); Test Coverage audit (§7, 2/6) still due.

---

## 2026-07-14 — Slice 2: persistent audio player (progressive enhancement)

- Tried patty on a real demo (`ai-at-testo/`, 5 episodes). Confirmed the cover doesn't
  render because the feed points at a placeholder domain (`mypodcast.example.com`) — patty
  references the cover URL verbatim and doesn't copy it locally yet. Sharpened the backlog
  "fix the cover" item (agreed as a real upcoming slice).
- **Flagged an architectural conflict before building:** porting Richard's JS player
  collides with the `§4` "JavaScript-free" rule. Discussed and agreed to revise the rule to
  *"JavaScript only as progressive enhancement, with a mandatory no-JS fallback."*
- Brainstormed + spec'd the slice (`docs/superpowers/specs/2026-07-14-audio-player-design.md`).
  Decided: link-to-mp3 baseline (chosen over native `<audio controls>` fallback for scale —
  500+ episodes = 500+ media elements), full player port **minus** ~35 lines (dropped the
  per-card glyph flip → CSS-only active highlight, dropped `data-src`, play-link-only click).
- Built test-first (TDD): 4 new generator tests (play links, player region + script,
  `player.js` copied, no native `<audio controls>`). **14 tests green, ruff clean.**
- Verified in a real browser (headless): click plays the right file with no navigation
  (`preventDefault`), seek + time + toggle + active highlight all work, no JS errors beyond
  the known cover 404. Screenshot confirmed layout.
- Docs updated: `§4` rule, `ADR-0003`, README (3 spots), CHANGELOG, version → **0.2.0**.
- **Next session:** the 100+ episode demo generator (to stress the player at scale, likely
  outside the repo — see backlog), then the cover fix. Audit rotation resumes at Test
  Coverage (dimension 2/6).

---

## 2026-07-12 — Architecture audit + session close

- Pushed slice 1 to Codeberg (`origin/main`, fast-forward). Repo live.
- Ran an **Architecture audit** (§7, dimension 1/6). Verdict: healthy seams, no rework.
  Two findings filed to BACKLOG: local cover download (core "self-contained" invariant —
  candidate next slice) and a malformed/empty-feed guard (`bozo`).
- Captured a future direction in BACKLOG # Ideas: theming / multiple design options via
  selectable template sources. Keeping the default simple for now.
- **Next session starts here:** pick between the cover-download slice and the feed-guard
  slice; audit rotation resumes at dimension 2/6 (Test Coverage).

---

## 2026-07-12 — Slice 1: feed → static site (shipped)

- Built the first vertical slice end-to-end, test-first (TDD): `patty <feed.xml> -o ./output`.
- Modules: `models.py` (Show/Episode), `parser.py` (feedparser + direct XML for the
  itunes:image cover), `generator.py` (Jinja2 render + audio/feed copy), `cli.py` (argparse).
- Templates mirror Richard (`base.html` / `index.html` / `style.css`), JS-free; native
  `<audio controls>` per episode; retro palette + auto light/dark.
- **12 tests green, ruff clean.** Verified with a real end-to-end run — index.html renders
  correctly (episodes newest-first, durations formatted, iTunes cover wins, RSS in footer).
- Decisions locked: ADR-0000 (feedparser), ADR-0001 (RSS+itunes only), ADR-0002 (mirror Richard).
- Value delivered: a podcaster can point patty at an exported feed + audio and get a
  browsable, self-contained site they own.
- **Not yet done:** `git init` (no repo yet — awaiting your go). Next candidate slices in
  BACKLOG: legal pages, local cover download, richer descriptions.

---

## 2026-07-12 — Project kickoff / scaffolding

- Created the collaboration standard (`CLAUDE.md`) and the `specs/` + `docs/` workspace.
- Product in one line: Python CLI that renders a Podcasting 2.0 RSS feed into a self-contained static podcast website in a subfolder.
- **No code written yet** — following the concept-first rule.
- Next: iterate on `specs/CONCEPT.md`, confirm conventions in `CLAUDE.md §4`, and pick the first vertical slice.
- Open architectural decision logged: how to parse the pod2.0 feed (see `ADR-0000`).
