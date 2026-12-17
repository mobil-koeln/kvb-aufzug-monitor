import json
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from kvb_aufzug import feed, geo
from kvb_aufzug.config import TZ

REPO = Path(__file__).resolve().parents[1]
T0 = datetime(2026, 12, 17, 19, 0, tzinfo=timezone.utc)
MIN15 = timedelta(minutes=15)


@pytest.fixture
def project(tmp_path, monkeypatch):
    """Leeres Projektverzeichnis mit Stadtteil-Geometrie und README-Vorlage."""
    (tmp_path / "data" / "geo").mkdir(parents=True)
    shutil.copy(REPO / "data" / "geo" / "stadtteile.geojson", tmp_path / "data" / "geo")
    shutil.copy(REPO / "README.md", tmp_path / "README.md")
    monkeypatch.setenv("KVB_AUFZUG_ROOT", str(tmp_path))
    geo.load.cache_clear()
    geo.city_outline.cache_clear()
    yield tmp_path
    geo.load.cache_clear()
    geo.city_outline.cache_clear()


def unit(id, station="2", short="Neumarkt", stamp=None):
    p = {"Kennung": id, "Bezeichnung": f"Aufzug - HÜ ({short})", "Haltestellenbereich": station, "Info": None}
    if stamp:
        p["timestamp"] = stamp.astimezone(TZ).strftime("%Y-%m-%dT%H:%M:%S")
    return {"geometry": {"type": "Point", "coordinates": [6.9488, 50.9365]}, "properties": p}


def dump(features, encoding="utf-8"):
    return json.dumps({"features": features}, ensure_ascii=False).encode(encoding)


def feeds(now, lifts=(), stairs=(), stamp=None, **override):
    """Ersatz für feed.fetch: Bestand A1–A4 und F01–F20, gestört sind lifts und stairs.
    override: Feedname=bytes oder Exception."""
    stamp = stamp or now
    data = {
        "haltestellenbereiche": dump([{"properties": {"Haltestellenbereich": "2", "Haltestellenname": "Neumarkt"}},
                                      {"properties": {"Haltestellenbereich": "9", "Haltestellenname": "Köln Süd"}}]),
        "aufzuege": dump([unit(f"A{i}", "2" if i < 3 else "9") for i in range(1, 5)]),
        "fahrtreppen": dump([unit(f"F{i:02d}") for i in range(1, 21)]),
        "aufzugsstoerung": dump([unit(i, stamp=stamp) for i in lifts]),
        "fahrtreppenstoerung": dump([unit(i, stamp=stamp) for i in stairs], "latin-1"),
    } | override

    def fetch(name):
        if isinstance(data[name], Exception):
            raise data[name]
        return data[name]

    return fetch


DOWN = feed.FeedError("kaputt")
