# Decisions — patty

Lightweight ADRs. Newest first. Each: context → decision → consequences.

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
