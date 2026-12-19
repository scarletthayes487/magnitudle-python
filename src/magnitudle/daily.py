"""Read today's estimation rounds from the public daily feed.

The reader is read-only and defensive: it fetches the public JSON
feed, extracts each round's target name and true size in metres, and
raises a clear error if the feed is unreachable or its shape changes.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass

DEFAULT_FEED_URL = "https://www.magnitudle.net/api/app/today"


class FeedError(RuntimeError):
    """Raised when the daily feed cannot be read or parsed."""


@dataclass(frozen=True)
class DailyRound:
    name: str
    size_metres: float


@dataclass(frozen=True)
class DailyGame:
    date: str
    rounds: tuple[DailyRound, ...]


def parse_daily(payload: dict) -> DailyGame:
    """Parse a decoded daily-feed payload into a DailyGame."""
    try:
        date = str(payload["gameToday"])
        rounds_raw = payload["sizeItUp"]["regular"]["rounds"]
    except (KeyError, TypeError) as exc:
        raise FeedError(f"unexpected feed shape: missing {exc}") from None
    rounds = []
    for entry in rounds_raw:
        target = entry.get("target", {}) if isinstance(entry, dict) else {}
        name = target.get("name")
        size = target.get("realM")
        if name is None or size is None:
            continue
        rounds.append(DailyRound(name=str(name), size_metres=float(size)))
    if not rounds:
        raise FeedError("feed contained no usable rounds")
    return DailyGame(date=date, rounds=tuple(rounds))


def fetch_daily(url: str = DEFAULT_FEED_URL, timeout: float = 10.0) -> DailyGame:
    """Fetch and parse today's rounds from ``url``."""
    request = urllib.request.Request(url, headers={"User-Agent": "magnitudle-python/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise FeedError(f"could not read daily feed: {exc}") from None
    return parse_daily(payload)
