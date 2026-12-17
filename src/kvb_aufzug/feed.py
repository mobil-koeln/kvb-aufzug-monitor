"""Abruf und Parsen der Open-Data-Feeds der KVB."""

from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass
from datetime import datetime, timedelta

import pandas as pd
import requests

from .config import KVB_URL, STALE_MINUTES, TZ, USER_AGENT

UNIT_COLUMNS = ["id", "haltestelle_id", "kurz", "lat", "lng"]


class FeedError(RuntimeError):
    """Der Feed ist nicht erreichbar oder nicht lesbar."""


@dataclass
class Outages:
    units: pd.DataFrame  # gestörte Anlagen, Spalten UNIT_COLUMNS
    feed_time: datetime | None  # Stand laut Feed; None, wenn keine Störung gemeldet ist

    def stale(self, now: datetime) -> bool:
        return self.feed_time is not None and now - self.feed_time > timedelta(minutes=STALE_MINUTES)


def fetch(name: str, attempts: int = 2) -> bytes:
    # Manche Runner von GitHub bekommen gar keine Verbindung zum Server der KVB. Dann hilft auch Warten nicht:
    # kurz versuchen, aufgeben, beim nächsten Lauf gibt es einen anderen Runner.
    last: Exception | None = None
    for i in range(attempts):
        try:
            r = requests.get(KVB_URL.format(name), timeout=(10, 30), headers={"User-Agent": USER_AGENT})
            r.raise_for_status()
            return r.content
        except requests.RequestException as e:
            last = e
            if i < attempts - 1:
                time.sleep(5 * (i + 1))
    raise FeedError(f"{name} nicht erreichbar: {last}")


def _features(raw: bytes) -> list[dict]:
    """Die Feeds sind teils UTF-8, teils Latin-1 kodiert, ohne es im Header anzugeben."""
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
    try:
        features = json.loads(text)["features"]
    except (ValueError, KeyError, TypeError) as e:
        raise FeedError(f"Feed nicht lesbar: {e!r}") from e
    if not isinstance(features, list):
        raise FeedError("Feed nicht lesbar: features ist keine Liste")
    return features


def _units(features: list[dict]) -> pd.DataFrame:
    rows = []
    for f in features:
        try:
            p = f["properties"]
            lng, lat = (f.get("geometry") or {}).get("coordinates") or (float("nan"), float("nan"))
            m = re.search(r"\((.*)\)\s*$", p.get("Bezeichnung") or "")
            rows.append((p["Kennung"], str(p.get("Haltestellenbereich") or ""), m.group(1) if m else "",
                         round(float(lat), 5), round(float(lng), 5)))
        except (KeyError, TypeError, ValueError) as e:
            raise FeedError(f"Anlage im Feed nicht lesbar: {e!r}") from e
    return pd.DataFrame(rows, columns=UNIT_COLUMNS).drop_duplicates("id")


def parse_outages(raw: bytes) -> Outages:
    features = _features(raw)
    units = _units(features)
    try:  # Ortszeit ohne Zeitzone
        times = [datetime.fromisoformat(f["properties"]["timestamp"]).replace(tzinfo=TZ) for f in features]
    except (KeyError, TypeError, ValueError) as e:
        raise FeedError(f"Zeitstempel im Feed nicht lesbar: {e!r}") from e
    return Outages(units, max(times, default=None))


def parse_inventory(raw: bytes) -> pd.DataFrame:
    units = _units(_features(raw))
    if units.empty:
        raise FeedError("Bestand ist leer")
    return units


def parse_stations(raw: bytes) -> dict[str, str]:
    """Nummer des Haltestellenbereichs -> Name."""
    try:
        return {str(f["properties"]["Haltestellenbereich"]): f["properties"]["Haltestellenname"] for f in _features(raw)}
    except (KeyError, TypeError) as e:
        raise FeedError(f"Haltestellen nicht lesbar: {e!r}") from e
