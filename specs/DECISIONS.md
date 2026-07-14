# Decisions — patty

Lightweight ADRs. Newest first. Each: context → decision → consequences.

---

## ADR-0003 — Persistent audio player, progressively enhanced

**Status:** ACCEPTED (2026-07-14)

**Context:** ADR-0002 chose a native `<audio controls>` per episode to keep v1 JavaScript-
free. At scale (100–500+ episodes) that means one media element per episode, no "now
playing" continuity, and a heavy repetitive UI. Richard already has a nicer single-player
solution, but it requires JavaScript.

**Decision:** Adopt Richard's persistent "now playing" bar (one shared `<audio>` element),
ported and trimmed, as a **progressive enhancement**. The no-JS baseline is a plain link
from each episode to its audio file; `player.js` intercepts those links and plays them in
the bar. This revises `CLAUDE.md §4`: the rule changes from "JavaScript-free" to
"JavaScript only as progressive enhancement, with a mandatory no-JS fallback." The
per-episode `<audio controls>` from ADR-0002 is retired.

**Consequences:** O(1) media elements regardless of episode count; playback survives
scrolling. The site must always remain usable with JS disabled — every enhancement needs a
working fallback. Trim vs. Richard: no per-card glyph flip (active episode shown via CSS
only), no `data-src` (the link's `href` is the source), play-link-only click (not whole
card). A per-episode cover thumbnail stays out (no per-episode cover in the data model —
ADR-0001).

---

## ADR-0002 — Mirror Richard's stack and single-page template

**Status:** ACCEPTED (2026-07-12)

**Context:** patty is the mirror image of `~/Workbench/richard` (ID3 → site). We want a
familiar, proven toolchain and a near-identical output.

**Decision:** Python 3.10+, `venv` + `pip` (editable install), `pytest`, `ruff`, Jinja2
templates, `markdown` for optional legal pages. Reuse Richard's `base.html` / `index.html`
/ `style.css` structure, minus the JavaScript player (v1 is JS-free; a plain
`<audio controls>` per episode replaces the sticky player).

**Consequences:** Low-friction start; consistency across the two projects. No JS means no
custom player UI in v1.

---

## ADR-0001 — v1 data model: established RSS 2.0 + itunes only

**Status:** ACCEPTED (2026-07-12)

**Context:** Podcasting 2.0 adds `podcast:*` extensions (transcripts, chapters, persons,
funding, value). We want a simple, safe first version.

**Decision:** Render only long-established, widely-supported feed elements: core RSS 2.0
plus the `itunes:` namespace (author, image, duration, episode). Defer all `podcast:*`
extensions and per-episode cover art to the backlog.

**Consequences:** Broad feed compatibility, minimal parsing risk. Newer 2.0 features are
out of scope until later slices.

---

## ADR-0000 — Feed parsing library: feedparser

**Status:** ACCEPTED (2026-07-12) — supersedes the original open question.

**Context:** We considered `feedparser`, direct `xml.etree`/`lxml` parsing, or a hybrid.
Given ADR-0001 (established RSS + itunes only, no `podcast:*` extensions), the parser only
needs the fields `feedparser` handles natively and robustly.

**Decision:** Use `feedparser`. It reads core RSS 2.0 and the `itunes:` namespace out of
the box, exactly matching the v1 data model. Its weaker support for newer `podcast:*`
tags is irrelevant to v1 scope.

**Consequences:** Minimal parsing code, resilient to real-world feed quirks. Revisit if/when
we adopt `podcast:*` extensions (may need supplemental direct XML parsing then).
