from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Episode:
    title: str
    published: datetime
    description: str
    audio_url: str
    audio_filename: str
    duration: int | None = None
    number: int | None = None

    @property
    def duration_formatted(self) -> str:
        """Human-readable duration, e.g. '31:20' or '1:05:00'."""
        if self.duration is None:
            return ""
        hours, rem = divmod(self.duration, 3600)
        minutes, seconds = divmod(rem, 60)
        if hours:
            return f"{hours}:{minutes:02d}:{seconds:02d}"
        return f"{minutes}:{seconds:02d}"


@dataclass
class Show:
    title: str
    link: str
    description: str
    language: str
    author: str
    cover_url: str | None = None
    episodes: list[Episode] = field(default_factory=list)
