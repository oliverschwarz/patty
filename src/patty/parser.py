"""Parse an RSS podcast feed into patty's data model.

Relies on the established RSS 2.0 + itunes namespace (see ADR-0001). feedparser
handles almost everything; the one exception is the channel cover image, where
feedparser collapses <itunes:image> and <image> into a single last-wins field.
We read the itunes:image href directly so the high-res square art wins.
"""

import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import PurePosixPath
from urllib.parse import urlparse

import feedparser

from patty.models import Episode, Show

ITUNES_NS = "http://www.itunes.com/dtds/podcast-1.0.dtd"


def parse_feed(feed_content: str) -> Show:
    parsed = feedparser.parse(feed_content)
    channel = parsed.feed

    episodes = [_parse_episode(entry) for entry in parsed.entries]
    episodes.sort(key=lambda ep: ep.published, reverse=True)

    return Show(
        title=channel.get("title", ""),
        link=channel.get("link", ""),
        description=channel.get("description", ""),
        language=channel.get("language", ""),
        author=channel.get("author", ""),
        cover_url=_cover_url(feed_content, channel),
        episodes=episodes,
    )


def _parse_episode(entry) -> Episode:
    enclosures = entry.get("enclosures") or []
    audio_url = enclosures[0].get("href", "") if enclosures else ""
    filename = PurePosixPath(urlparse(audio_url).path).name

    raw_number = entry.get("itunes_episode")
    number = int(raw_number) if raw_number and str(raw_number).isdigit() else None

    return Episode(
        title=entry.get("title", ""),
        published=_to_datetime(entry.get("published_parsed")),
        description=entry.get("description", ""),
        audio_url=audio_url,
        audio_filename=filename,
        duration=_parse_duration(entry.get("itunes_duration")),
        number=number,
    )


def _to_datetime(struct_time) -> datetime:
    if struct_time is None:
        return datetime.min
    return datetime(*struct_time[:6])


def _parse_duration(value: str | None) -> int | None:
    """itunes:duration is either total seconds ('1800') or H:MM:SS / MM:SS."""
    if not value:
        return None
    value = value.strip()
    if ":" in value:
        seconds = 0
        for part in value.split(":"):
            if not part.isdigit():
                return None
            seconds = seconds * 60 + int(part)
        return seconds
    return int(value) if value.isdigit() else None


def _cover_url(feed_content: str, channel) -> str | None:
    itunes_image = _itunes_channel_image(feed_content)
    if itunes_image:
        return itunes_image
    image = channel.get("image")
    if image:
        return image.get("href")
    return None


def _itunes_channel_image(feed_content: str) -> str | None:
    try:
        root = ET.fromstring(feed_content.encode("utf-8"))
    except (ET.ParseError, ValueError):
        return None
    channel = root.find("channel")
    if channel is None:
        return None
    image = channel.find(f"{{{ITUNES_NS}}}image")
    return image.get("href") if image is not None else None
