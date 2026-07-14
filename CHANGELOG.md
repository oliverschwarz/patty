# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project
adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- `tools/make_demo_feed.py` — dev-only generator for large synthetic demo feeds (many
  generated episodes over one shared audio file) to stress-test rendering and the player at
  scale. Not part of the shipped `patty` CLI.

## [0.2.0] - 2026-07-14

### Added

- Persistent "now playing" player bar with seek, elapsed/total time, and play/pause, backed
  by a single shared audio element — playback continues while scrolling and scales to
  hundreds of episodes.
- `player.js`, copied into the output folder alongside the stylesheet.

### Changed

- Each episode now shows a play control that links directly to its audio file. With
  JavaScript enabled, `player.js` upgrades these links into the shared player bar
  (progressive enhancement); with JavaScript disabled, the links remain a working fallback.
- Architectural rule (`CLAUDE.md §4`) revised from "JavaScript-free" to "JavaScript only as
  progressive enhancement, with a mandatory no-JS fallback" (see ADR-0003).

### Removed

- The per-episode native `<audio controls>` player (replaced by the shared player bar).

## [0.1.0] - 2026-07-12

### Added

- First vertical slice: `patty <feed.xml> -o ./output` renders a self-contained static
  podcast site from an RSS feed.
- Parses core RSS 2.0 + `itunes:` fields (title, description, link, language, author,
  cover image; per-episode title, date, description, duration, number, audio enclosure).
- Single-page `index.html`, episodes newest-first, each with a native `<audio controls>`
  player. JavaScript-free, semantic HTML5.
- Copies referenced audio files and the feed itself into the output folder.
- Retro stylesheet with automatic light/dark mode.
