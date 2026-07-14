# Backlog — patty

`# Now` = next up, prioritized. `# Later` = deferred but intended. `# Ideas` = maybe.
`# Done` = shipped, newest first (details live in `specs/SESSION.md`).

## Now

User-facing episode content — the next priority, chosen over the URL-mirror feature because
listeners get more value from richer episodes than from a built-in downloader.

- **Shownotes:** render rich HTML episode descriptions from `<content:encoded>`, falling
  back to plain-text `<description>`. Not a `podcast:*` extension — the `content:` namespace
  is widely supported, so this is the lowest-risk of the three.
- **Chapters:** render per-episode chapters from `<podcast:chapters>` (a JSON chapter file).
- **Transcripts:** surface per-episode transcripts from `<podcast:transcript>` (link, and/or
  inline rendering of VTT/SRT/HTML).

> ⚠️ **Architectural note:** chapters and transcripts are Podcasting 2.0 (`podcast:*`)
> extensions, which `ADR-0001` deliberately deferred ("v1 = established RSS 2.0 + itunes
> only"). Building them means revising `ADR-0001` with a new ADR — the same flag-and-decide
> step we did for the player (`§4` → `ADR-0003`). To settle at brainstorm time, per-feature.

## Later

### Product / robustness

- **Fix the cover (agreed):** download/copy the show cover image locally so output is fully
  self-contained (currently referenced by remote URL — e.g. the `ai-at-testo` demo points at
  a placeholder domain, so no image renders). Handle a remote `href` or a local file next to
  the feed; copy into the output and rewrite `<img src>`. *(Core self-contained invariant.)*
- **Mirror a live podcast from a feed URL (big; decompose):** give patty an RSS feed URL; it
  creates a local folder, renders the site, and downloads all episode audio (and the cover)
  in parallel, so the result can be uploaded to a new host as-is. Turns patty into a
  migration tool. Needs a brainstorm + ADR (HTTP client: stdlib `urllib` +
  `ThreadPoolExecutor` vs. `httpx`). Likely slices: ① accept URL + fetch/parse feed;
  ② parallel audio download; ③ cover download + rewrite the copied `feed.xml`'s enclosure/
  cover URLs to local paths. Subsumes "fix the cover". *(Deferred — users can assemble their
  own feed + audio folder manually for now.)*
- Guard against malformed/empty feeds: fail loudly instead of emitting an empty site.
  feedparser exposes `bozo` / `bozo_exception`. *(From architecture audit.)*
- Legal pages: render optional `imprint.md` / `privacy.md` into `imprint.html` /
  `privacy.html` with footer links (already wired as `has_imprint` / `has_privacy` flags).
- Per-episode cover art (`<itunes:image>` on items; dropped from the v1 data model).
- Working with demo/test podcasts **outside** the repo on macOS: document a clean convention
  (absolute paths, a `~/dev/patty-project/` location, or an env var) so experimenting never
  clutters git.
- Validate output against W3C HTML/CSS validators as part of the test suite.

### Distribution, packaging & release process

Goal: make patty easy for non-CLI users — no manual venv/pip — and give it a proper,
automated release process. **Decision: use Woodpecker CI** (Codeberg's shared, donation-
funded Linux runners; lighter than Forgejo Actions, which is off on this repo). Big effort,
decompose into slices. **Needs an ADR** — shifts `CLAUDE.md §4` from "pip + venv" to a
bundled-distribution model.

- **Ship a single-file `.pyz` bundle** (via `shiv`): bundles patty + its pure-Python deps
  into one file, so users run `python3 patty.pyz feed.xml -o site` — no venv, no pip, no
  internet. (Viable precisely because all deps are pure Python — protect that property.)
  Secondary install path: document `pipx install` for a persistent `patty` command.
- **Automated release pipeline (Woodpecker):** on a tag push (`v*`), build the pyz in a
  clean `python` container, compute `SHA256SUMS`, and attach both to the Codeberg release —
  so `git push --tags` alone produces a downloadable release. One-time setup split:
  *user* enables the repo at `ci.codeberg.org` + generates a `RELEASE_TOKEN` secret;
  *Claude* writes/commits the tested `.woodpecker.yml`.
- **Per-release documentation:** auto-generate release notes / versioned docs as part of the
  pipeline (e.g. from `CHANGELOG.md`), and publish a formal Codeberg Release per tag.
- **Sign & verify the `.pyz` release** (stored recommendation, 2026-07-14): once the
  automated `.pyz` build ships, add integrity + authenticity so users can trust the
  download. Proportionate plan:
  1. `SHA256SUMS` attached to every release *(integrity — must-have, free)*.
  2. A **minisign** (Ed25519) signature + the public key pinned in the README
     *(authenticity — low friction; verify with `minisign -V -P <key> -m patty.pyz`)*.
  3. A "Verifying your download" section in the README documenting both checks.
  4. Reproducible builds (pinned Python + deps) so the paranoid can rebuild-and-compare.
  Note: a `.pyz` run via `python3` needs **no** paid code-signing certificate and dodges
  macOS Gatekeeper (unlike a PyInstaller binary). Sigstore/SLSA provenance = later, if
  patty gains a real audience.

### Test coverage (from 2026-07-14 audit)

- Unit-test `Episode.duration_formatted` directly — especially the `≥1h` branch (`H:MM:SS`),
  which no fixture currently exercises (all sample durations are <1h).
- Test the generator's "skip missing audio" branch (`generator.py` `_copy_audio`): a feed
  referencing an absent file should still render the site, just not copy that file.
  Load-bearing for partial/real-world inputs; currently untested.
- Parser robustness tests: missing `pubDate` (→ `datetime.min`), missing `<enclosure>`,
  non-digit episode number/duration, and no cover image (→ `None`). Pin these silent
  fallbacks. (Dovetails with the `bozo` guard above.)
- Headless-browser (Playwright) smoke test for `player.js`: click a play link → audio plays.
  The suite asserts only that the hooks exist, not that the enhancement works. Heavier.
- Minor: cover the CLI `--input-dir` and `--version` paths.

## Ideas

- Themes / design options: multiple colour schemes and layouts, likely via selectable
  template sources (e.g. `--theme <name>`). Keep the default simple for now.
- Remaining Podcasting 2.0 extensions, feed permitting: `podcast:person`,
  `podcast:funding`, `podcast:value`.

## Done

- **Slice 3 (dev tooling):** `tools/make_demo_feed.py` — seeded generator for large demo
  feeds (N episodes over one shared mp3). Test-first incl. parser-compatibility. 19 tests.
- **Slice 2:** persistent audio player (progressive enhancement) — link-to-mp3 baseline +
  `player.js` shared bar. Revised `§4`; `ADR-0003`. **v0.2.0.**
- **Slice 1:** `patty <feed.xml> -o ./output` → parse feed, copy audio, render a
  self-contained `index.html`. Mirrors Richard's templates. **v0.1.0.**
- Sharpened `CONCEPT.md`; confirmed conventions (`§4`); chose the first vertical slice.
