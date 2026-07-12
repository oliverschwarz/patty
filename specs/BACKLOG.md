# Backlog — patty

## Now

- [x] Sharpen `specs/CONCEPT.md` and agree on it.
- [x] Confirm project conventions in `CLAUDE.md §4`.
- [x] Decide the first vertical slice.
- [x] **Slice 1:** `patty <feed.xml> -o ./output` → parse feed, copy audio, render one
      self-contained `index.html` (show header + episodes with `<audio controls>`),
      mirroring Richard's templates (JS-free). Test-first. **Done — 12 tests green.**

## Later

- Legal pages: render optional `imprint.md` / `privacy.md` into `imprint.html` /
  `privacy.html` with footer links (mirrors Richard; already wired as `has_imprint` /
  `has_privacy` template flags).
- Download the show cover image locally so output is fully self-contained (currently the
  cover is referenced by its remote URL).
- Validate output against W3C HTML/CSS validators as part of the test suite.
- Per-episode cover art (`<itunes:image>` on items; dropped from v1 data model).
- Podcasting 2.0 extensions, feed permitting: `podcast:transcript`, `podcast:chapters`, `podcast:person`, `podcast:funding`, `podcast:value`.
- Rich HTML descriptions (`<content:encoded>`) instead of plain-text `<description>`.

## Ideas

- (empty)
