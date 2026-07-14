# Backlog — patty

## Now

- [x] Sharpen `specs/CONCEPT.md` and agree on it.
- [x] Confirm project conventions in `CLAUDE.md §4`.
- [x] Decide the first vertical slice.
- [x] **Slice 1:** `patty <feed.xml> -o ./output` → parse feed, copy audio, render one
      self-contained `index.html` (show header + episodes with `<audio controls>`),
      mirroring Richard's templates (JS-free). Test-first. **Done — 12 tests green.**
- [x] **Slice 2:** persistent audio player as progressive enhancement — link-to-mp3
      baseline + `player.js` shared player bar (seek, time, play/pause, active highlight).
      Revised `§4` rule; `ADR-0003`. Test-first. **Done — 14 tests green (v0.2.0).**

## Later

- Working with demo/test podcasts **outside** the patty repo on macOS: find and
  document a clean way to keep podcast input (feed + audio) and rendered output out
  of the project folder, so experimenting never clutters git. Discuss approach
  (absolute paths, a conventional `~/dev/podcast-demos/` location, an env var, or a
  `--input-dir`/output convention) before implementing.
- Legal pages: render optional `imprint.md` / `privacy.md` into `imprint.html` /
  `privacy.html` with footer links (mirrors Richard; already wired as `has_imprint` /
  `has_privacy` template flags).
- **Fix the cover (agreed):** download/copy the show cover image locally so output is
  fully self-contained (currently the cover is referenced by its remote URL — e.g. the
  `ai-at-testo` demo points at a placeholder domain, so no image renders). Handle both a
  remote `href` and a local file sitting next to the feed; copy into `output/` and
  rewrite `<img src>` to the local copy. *(Architecture audit: core invariant, not a
  nice-to-have.)*
- Guard against malformed/empty feeds: fail loudly instead of emitting an empty site.
  feedparser exposes `bozo` / `bozo_exception`. *(From architecture audit.)*
- Validate output against W3C HTML/CSS validators as part of the test suite.
- Per-episode cover art (`<itunes:image>` on items; dropped from v1 data model).
- Podcasting 2.0 extensions, feed permitting: `podcast:transcript`, `podcast:chapters`, `podcast:person`, `podcast:funding`, `podcast:value`.
- Rich HTML descriptions (`<content:encoded>`) instead of plain-text `<description>`.

## Ideas

- Themes / design options: support multiple color schemes and layouts, likely via
  selectable template sources (e.g. `--theme <name>` picking a template + CSS set).
  Keep the default simple for now.
