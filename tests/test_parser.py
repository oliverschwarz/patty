from pathlib import Path

from patty.parser import parse_feed

FIXTURE = Path(__file__).parent / "fixtures" / "sample_feed.xml"


def load() -> str:
    return FIXTURE.read_text(encoding="utf-8")


def test_parses_show_metadata():
    show = parse_feed(load())

    assert show.title == "The Sample Cast"
    assert show.link == "https://example.com/podcast"
    assert show.description == "A demo podcast about nothing in particular."
    assert show.language == "en"
    assert show.author == "Jane Doe"
    assert show.cover_url == "https://example.com/cover.jpg"


def test_parses_episodes():
    show = parse_feed(load())

    assert len(show.episodes) == 2
    first = show.episodes[0]
    assert first.title == "Episode Two: The Sequel"
    assert first.description == "The second episode, where more happens."
    assert first.audio_url == "https://example.com/audio/ep2.mp3"
    assert first.audio_filename == "ep2.mp3"
    assert first.number == 2


def test_episodes_sorted_newest_first():
    show = parse_feed(load())

    titles = [ep.title for ep in show.episodes]
    assert titles == ["Episode Two: The Sequel", "Episode One: The Beginning"]


def test_parses_duration_from_hms_and_seconds():
    show = parse_feed(load())

    # ep2 uses HH:MM:SS -> 31*60 + 20 = 1880
    assert show.episodes[0].duration == 1880
    # ep1 uses plain seconds
    assert show.episodes[1].duration == 1800


def test_cover_falls_back_to_legacy_image():
    feed = load().replace(
        '<itunes:image href="https://example.com/cover.jpg"/>', ""
    )

    show = parse_feed(feed)

    assert show.cover_url == "https://example.com/cover-legacy.jpg"
