"""Ablage: aktueller Stand und monatliche, nur angehängte CSV-Logs.

data/current/anlagen.csv      alle Aufzüge und Fahrtreppen mit aktuellem Status
data/wechsel/YYYY-MM.csv      eine Zeile je Statuswechsel (Grundlage aller Auswertungen)
data/snapshots/YYYY-MM.csv    eine Zeile je Abruf und Anlagenart
data/stoerungen.csv           daraus abgeleitet: eine Zeile je Störung mit Beginn, Ende und Dauer
data/state/meta.json          letzter Abruf

Abgeschlossene Monate werden zu YYYY-MM.csv.gz komprimiert. Der laufende Monat bleibt
reines CSV, damit Git nur angehängte Zeilen speichern muss.
"""

from __future__ import annotations

import gzip
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .config import TS_FORMAT, TZ, data_dir

UNIT_COLUMNS = ["typ", "id", "haltestelle_id", "haltestelle", "lat", "lng", "bestand", "status", "first_seen"]
LOGS = {
    "wechsel": ["ts", "vorher", "typ", "id", "status"],
    "snapshots": ["ts", "typ", "feed_ts", "status", "anlagen", "gestoert"],
}
OUTAGE_COLUMNS = ["typ", "id", "haltestelle", "beginn", "beginn_nach", "ende", "ende_nach", "dauer_h"]
NUMERIC = {"lat": float, "lng": float, "bestand": int, "anlagen": int, "gestoert": int}


def fmt_ts(dt: datetime | None) -> str:
    return "" if dt is None or pd.isna(dt) else dt.astimezone(timezone.utc).strftime(TS_FORMAT)


def parse_ts(s: pd.Series) -> pd.Series:
    """Leere Zeichenketten werden zu NaT."""
    return pd.to_datetime(s.replace("", None), format=TS_FORMAT, utc=True)


def units_path() -> Path:
    return data_dir() / "current" / "anlagen.csv"


def outages_path() -> Path:
    return data_dir() / "stoerungen.csv"


def meta_path() -> Path:
    return data_dir() / "state" / "meta.json"


def _read(p: Path) -> pd.DataFrame:
    df = pd.read_csv(p, dtype=str, keep_default_na=False)
    for c, t in NUMERIC.items():
        if c in df:
            df[c] = pd.to_numeric(df[c]).astype(t)
    return df


def _write(df: pd.DataFrame, p: Path) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(p, index=False, lineterminator="\n")


def load_units() -> pd.DataFrame:
    p = units_path()
    return _read(p) if p.exists() else pd.DataFrame(columns=UNIT_COLUMNS)


def save_units(df: pd.DataFrame) -> None:
    _write(df[UNIT_COLUMNS].sort_values(["typ", "id"]), units_path())


def save_outages(df: pd.DataFrame) -> None:
    _write(df[OUTAGE_COLUMNS], outages_path())


def load_meta() -> dict:
    p = meta_path()
    return json.loads(p.read_text()) if p.exists() else {}


def save_meta(meta: dict) -> None:
    p = meta_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(meta, indent=2, sort_keys=True) + "\n")


def month_key(dt: datetime) -> str:
    return dt.astimezone(TZ).strftime("%Y-%m")


def append(log: str, rows: list[dict], now: datetime) -> None:
    if not rows:
        return
    p = data_dir() / log / f"{month_key(now)}.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows)[LOGS[log]].to_csv(p, mode="a", header=not p.exists(), index=False, lineterminator="\n")


def read_log(log: str) -> pd.DataFrame:
    d = data_dir() / log
    files = sorted([*d.glob("*.csv.gz"), *d.glob("*.csv")]) if d.exists() else []
    if not files:
        return pd.DataFrame(columns=LOGS[log])
    return pd.concat([_read(f) for f in files], ignore_index=True)


def compress_closed_months(now: datetime) -> None:
    for log in LOGS:
        for f in (data_dir() / log).glob("*.csv"):
            if f.stem < month_key(now):
                with f.open("rb") as src, gzip.GzipFile(f.with_suffix(".csv.gz"), "wb", mtime=0) as dst:
                    shutil.copyfileobj(src, dst)
                f.unlink()
