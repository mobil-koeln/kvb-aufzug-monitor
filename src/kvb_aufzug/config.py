"""Konstanten und Pfade."""

from __future__ import annotations

import os
from pathlib import Path
from zoneinfo import ZoneInfo

KVB_URL = "https://data.webservice-kvb.koeln/service/opendata/{}/json"
GEO_URL = (
    "https://geoportal.stadt-koeln.de/arcgis/rest/services/Basiskarten/kgg/MapServer/3/query"
    "?where=objectid+is+not+null&outFields=nummer,name,nr_stadtbezirk,stadtbezirk"
    "&returnGeometry=true&outSR=4326&f=geojson"
)
USER_AGENT = "kvb-aufzug-monitor (open data research)"

# Je Anlagenart: Feed mit den aktuellen Störungen, Feed mit dem Bestand, Einzahl, Mehrzahl.
TYPES = {
    "aufzug": ("aufzugsstoerung", "aufzuege", "Aufzug", "Aufzüge"),
    "fahrtreppe": ("fahrtreppenstoerung", "fahrtreppen", "Fahrtreppe", "Fahrtreppen"),
}
STATIONS_FEED = "haltestellenbereiche"

TZ = ZoneInfo("Europe/Berlin")
TS_FORMAT = "%Y-%m-%dT%H:%MZ"  # UTC, minutengenau

# Zeitstempel im Störungs-Feed älter als das: Der Feed gilt als eingefroren, der Abruf zählt nicht.
STALE_MINUTES = 90
# Waren zuletzt mindestens so viele Anlagen gestört und meldet der Feed plötzlich keine einzige mehr,
# ist er vermutlich kaputt. Der Abruf zählt nicht.
IMPLAUSIBLE_DROP = 10
# So lange darf ein Feed ohne brauchbaren Abruf bleiben, bevor README und Pipeline warnen. Einzelne Ausfälle sind
# normal: Ein Teil der Runner von GitHub erreicht den Server der KVB nicht.
ALERT_HOURS = 2
# Längere Lücken zwischen zwei brauchbaren Abrufen zählen nicht als beobachtete Zeit.
MAX_GAP_HOURS = 3
# Verfügbarkeit: Zeitraum und wie viele Stunden dafür mindestens beobachtet sein müssen.
WINDOW_DAYS = 30
MIN_OBSERVED_HOURS = 24

ROT = "#E2001A"


def root() -> Path:
    return Path(os.environ.get("KVB_AUFZUG_ROOT", Path.cwd())).resolve()


def data_dir() -> Path:
    return root() / "data"


def images_dir() -> Path:
    return root() / "docs" / "images"
