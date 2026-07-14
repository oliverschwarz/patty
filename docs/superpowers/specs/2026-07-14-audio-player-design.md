# Design — Persistent audio player (progressive enhancement)

**Date:** 2026-07-14
**Status:** Approved (brainstorm) — pending implementation plan
**Slice:** Replace patty's per-episode native `<audio controls>` with a single persistent
player bar, ported from Richard, driven by JavaScript as a progressive enhancement over a
plain per-episode audio link.

---

## Motivation

Patty currently renders one native `<audio controls>` element per episode. That degrades
badly at scale: a show with 100–500+ episodes produces 100–500+ media elements the browser
must construct and track, with no "now playing" continuity and a heavy, repetitive UI.

Richard already has a nicer solution: a single shared `<audio>` element plus a persistent
bottom "now playing" bar. We adopt it. Because it requires JavaScript, we also revise
patty's "JavaScript-free" architectural rule to "JavaScript **only** as progressive
enhancement, with a mandatory no-JS fallback."

## Scope

In:
- Rule change in `CLAUDE.md §4`.
- New `ADR-0003` revising the JS-free stance.
- Template: per-episode audio link (baseline) + persistent player bar + script (index only).
- New static asset `player.js` (trimmed port of Richard's, ~80 lines).
- `generator.py`: copy `player.js` into output alongside `style.css`.
- `style.css`: player bar, play-link button, active-episode highlight; remove `.episode-audio`.
- README updates (3 spots).
- Tests (pytest, on generated output).

Out (deferred / unchanged):
- Per-episode cover thumbnails (Richard has them; patty has no per-episode cover in its
  data model — `ADR-0001`; stays in backlog).
- Whole-card clickability (we bind the play **link** only).
- Headless-browser test of JS runtime behavior.
- Cover-image fix (separate backlog slice).

## Progressive-enhancement contract

- **Baseline (no JS):** every episode with audio renders
  `<a class="episode-play" href="<file>.mp3" target="_blank" rel="noopener">▶</a>`.
  Clicking opens the audio file in a new tab; the listing page stays put. The site is fully
  usable — browse and play — with JavaScript disabled.
- **Enhanced (JS on):** `player.js` intercepts clicks on `.episode-play`, cancels the
  navigation, loads that href into a single shared `<audio>`, and plays it in the persistent
  bottom bar (title, seek slider, current/total time, play/pause).

## Components

### Templates
- `index.html`
  - Per episode: replace `<audio class="episode-audio" controls …>` with the
    `.episode-play` link above.
  - At the end of the content block **only** (not `base.html`, so future imprint/privacy
    pages stay JS-free): the `#player` region (mirrors Richard) — one `<audio id="audio">`,
    play/pause button, `#player-title`, a range `#player-seek`, `#player-current` /
    `#player-duration`, all with the ids `player.js` expects — plus `<script src="player.js">`.

### `player.js` (new static asset)
Self-contained IIFE. Interface with the page = the DOM contract only (`#player`, `#audio`,
and `.episode-play` links). Trimmed from Richard's 115 lines to ~80:
- **Drop** the per-card play-glyph flip (Richard toggled it in three places). Active episode
  is shown by a CSS `.is-playing` class only; the authoritative play/pause state lives in the
  bottom bar.
- **Drop** the `data-src` attribute; read the audio URL from the link's `href`.
- **Add** `event.preventDefault()` on the intercepted link click (Richard used a `<button>`,
  which never navigates; we use an `<a href>`, which would).
- Click handling stays **delegated** (one listener on `document`, scoped to `.episode-play`)
  — O(1) listeners regardless of episode count.
- One `render()` reflects `audio.paused` to the bar's play/pause button + aria-label.
- Keep: `formatTime` (H:MM:SS / M:SS), seek slider wiring, `loadedmetadata`/`timeupdate`
  handlers, `audio.play().catch()` (swallows autoplay-policy rejections — intentional).

### `generator.py`
Copy `player.js` into `output/` the same way `style.css` is copied (from
`patty/templates/`). Generalize the asset copy so adding future static assets is trivial.

### `style.css`
Add `.player` (fixed bottom bar), `.episode-play` (button-styled link), `.episode.is-playing`
(active highlight). Remove the now-unused `.episode-audio` rules. Keep the retro palette and
auto light/dark.

## Data flow

RSS feed → `parser.py` (unchanged; `Episode.audio_filename` already exists) → `generator.py`
renders `index.html` with `.episode-play` links + player region, copies audio + `style.css` +
`player.js` → browser: no-JS plays via the link; JS plays via the shared `<audio>` in the bar.

No data-model change.

## Testing (TDD, pytest on generated output)

Red-first, asserting the rendered site:
1. Each audio episode renders `<a class="episode-play" href="…">` (baseline present).
2. The index contains the `#player` / `#audio` / `#player-seek` markup and
   `<script src="player.js">`.
3. `player.js` is copied into the output directory.
4. **No** per-episode `<audio controls>` remains (locks the behavior change).

pytest cannot exercise the JS runtime (no browser), so we test the **contract** the script
depends on — links, ids, copied script all present — and verify runtime behavior manually in
the browser. Honest boundary: the suite guarantees the enhancement *can* attach; the manual
check confirms it *does*.

## Documentation & decisions to update (Definition of Done)

- `CLAUDE.md §4` — replace "JavaScript-free" key rule with the progressive-enhancement rule:
  *"JavaScript is allowed only as progressive enhancement — a no-JS fallback must always be
  available. The site must be fully usable (browse + play audio) with JavaScript disabled."*
- `specs/DECISIONS.md` — add `ADR-0003 — Adopt a persistent audio player, progressively
  enhanced`, revising the JS-free consequence of `ADR-0002`.
- `README.md`:
  - Line 7: drop "no JavaScript"; state the script powers the player and the page works
    without it (episodes link directly to their audio).
  - Line 45: describe the persistent player bar + no-JS link fallback instead of "native
    audio player".
  - Output list: add `player.js` as an output file.
- `CHANGELOG.md` — log the user-facing change.
- `specs/SESSION.md` — session entry.

## Definition of Done

`main` stable (all tests pass, ruff clean) · README current · CHANGELOG updated · SESSION
updated · rule change + ADR-0003 recorded · verified by eye in the browser (play, seek,
pause, and the no-JS link fallback).
