# CONCEPT — patty

> **Status: DRAFT.** Iterate here first. No code, architecture, or tooling decisions until this is sharp and agreed upon.

## Vision (one sentence)

`patty` takes a Podcasting 2.0 RSS feed (and the podcast's episode audio files) as input and renders a simple, self-contained static podcast website into a subfolder — ready to upload to any plain web server.

## User value

Patty exists for one core moment: **you want to move your podcast off a hosting portal and onto your own static hosting, without losing your website.**

Today a podcaster's episodes, metadata, and web presence are locked inside a portal or a heavyweight CMS (the platform that also generates their site and RSS). Patty gives them an exit:

1. Download your RSS feed and all your episode audio files from wherever they live now.
2. Run `patty` against the feed.
3. Get a complete static website (HTML + CSS) that you own outright — copy it to any server and it just works.

No platform lock-in, no CMS, no database, no server-side code, no monthly fee. You own the files.

**The source can be anything that emits a Podcasting 2.0 / RSS feed** — a hosting portal like Podigee, a directory like Spotify, or a self-hosted WordPress site. Patty only cares about the feed (plus the audio), so it doesn't matter how much complex tech sat behind it; the output is always the same simple static site.

## Sibling project

This is the mirror image of **`~/Workbench/richard/`**, which we built together. Richard reads **ID3v2 tags from MP3 files** and generates a static site *plus* an RSS feed. Patty starts from the **RSS feed** and generates the site. Same philosophy — a simple Python CLI producing a self-contained, deployable static podcast site. Reuse Richard's patterns (CLI shape, self-contained output folder, semantic HTML, optional legal pages) where they fit.

## Use cases

- **Portal escape (primary):** A podcaster exports their feed + audio from a hosting platform (Podigee, Spotify, etc.) and runs patty to reproduce their site as static files they control.
- **Shed the CMS:** A self-hosted WordPress podcast — database, plugins, updates, attack surface — is replaced by a single static folder that serves the same public site with none of the moving parts.
- **Preserve a discontinued podcast:** A show that has ended can be kept online indefinitely as a durable, dependency-free static snapshot, retiring the complex infrastructure (WordPress + database) that used to run it.
- **Self-hosting a feed:** Someone already hosting their own RSS wants a browsable website to go with it, generated from the single source of truth they already maintain.

## Inputs & outputs

- **Input:** a Podcasting 2.0 RSS file (local path), plus the episode audio files the feed references, downloaded alongside it. Optionally, `imprint.md` / `privacy.md` markdown files in the input directory for legal/static pages the feed cannot provide (mirrors Richard).
- **Output:** a subfolder containing a static site — `index.html`, CSS, the audio files, the RSS itself, and `imprint.html` / `privacy.html` when the corresponding markdown files are present (linked from the footer) — deployable as-is.

## v1 website constraints (agreed)

- **Lightweight** and **semantic HTML5**.
- **No JavaScript.**
- **Valid HTML and valid CSS.**

## v1 data model (agreed)

Guiding principle: **rely on the older, still-valid, widely-supported feed elements (core RSS 2.0 + the established `itunes:` namespace). Skip the newer Podcasting 2.0 `podcast:` extensions for now.**

**Show (channel):**
- title ← `<title>`
- description ← `<description>`
- link ← `<link>`
- language ← `<language>`
- author ← `<itunes:author>` (plain string)
- cover ← `<itunes:image href>`, falling back to `<image><url>`

**Episode (item):**
- title ← `<title>`
- date ← `<pubDate>`
- duration ← `<itunes:duration>`
- episode number ← `<itunes:episode>` (optional; omit if absent)
- description ← `<description>` (plain text for now)
- audio ← local file copied from `<enclosure url=…>`

**Dropped for v1** (deferred to backlog): per-episode cover art; and the whole Podcasting 2.0 layer — `podcast:chapters`, `podcast:transcript`, `podcast:person`, `podcast:funding`, `podcast:value`.

**No-JS rendering:** each episode gets a plain `<audio controls>` element instead of Richard's JS play buttons + sticky player.

## Open questions (to resolve through dialog)

1. **First vertical slice** — the thinnest thing that renders in a browser.
2. **Design/branding** — feed artwork & a default theme, à la Richard's retro palette?

## Constraints

- Output must run from a dumb static server (no server-side code).
- Keep the toolchain simple; minimal dependencies.

## Trade-off principles

- Simplicity over completeness for v1.
- Correctness and validity (valid HTML/CSS, faithful feed parsing) over feature breadth.
