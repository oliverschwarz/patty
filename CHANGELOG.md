# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project
adheres to [Semantic Versioning](https://semver.org/).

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
