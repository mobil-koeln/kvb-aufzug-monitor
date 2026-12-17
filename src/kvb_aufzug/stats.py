"""Auswertungen: Störungen aus Statuswechseln, Dauer und Verfügbarkeit."""

from __future__ import annotations

from datetime import datetime, timedelta

import numpy as np
import pandas as pd

from . import store
from .config import MAX_GAP_HOURS, TYPES, TZ, WINDOW_DAYS

WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober",
          "November", "Dezember"]


def outages(changes: pd.DataFrame, units: pd.DataFrame) -> pd.DataFrame:
    """Eine Zeile je Störung, älteste zuerst.

    beginn/ende sind die Abrufe, in denen die Anlage zum ersten Mal gestört bzw. wieder in Betrieb war.
    beginn_nach/ende_nach sind die letzten brauchbaren Abrufe davor; dazwischen liegt der wahre Zeitpunkt.
    Fehlt beginn_nach, lief die Störung schon beim ersten Abruf: Die Dauer ist dann eine Untergrenze."""
    open_, rows = {}, []
    for c in changes.sort_values("ts", kind="stable").itertuples():
        key = (c.typ, c.id)
        if c.status == "defekt":
            open_[key] = {"typ": c.typ, "id": c.id, "beginn": c.ts, "beginn_nach": c.vorher, "ende": "", "ende_nach": ""}
        elif key in open_:
            rows.append(open_.pop(key) | {"ende": c.ts, "ende_nach": c.vorher})
    df = pd.DataFrame(rows + list(open_.values()), columns=["typ", "id", "beginn", "beginn_nach", "ende", "ende_nach"])
    names = {(u.typ, u.id): u.haltestelle for u in units.itertuples()}
    df["haltestelle"] = [names.get(k, k[1]) for k in zip(df["typ"], df["id"])]
    df["start"], df["stop"] = store.parse_ts(df["beginn"]), store.parse_ts(df["ende"])
    df["dauer_h"] = ((df["stop"] - df["start"]).dt.total_seconds() / 3600).round(2)
    df["offen"] = df["ende"] == ""
    df["mindestens"] = df["beginn_nach"] == ""
    return df.sort_values(["beginn", "typ", "id"]).reset_index(drop=True)


def good_polls(snaps: pd.DataFrame, typ: str) -> pd.DataFrame:
    """Brauchbare Abrufe einer Anlagenart mit der Zeit bis zum nächsten (stunden); lange Lücken zählen 0."""
    s = snaps[(snaps["typ"] == typ) & (snaps["status"] == "ok")].copy()
    s["time"] = store.parse_ts(s["ts"])
    s = s.sort_values("time").reset_index(drop=True)
    gap = (s["time"].shift(-1) - s["time"]).dt.total_seconds() / 3600
    s["stunden"] = gap.where(gap <= MAX_GAP_HOURS, 0.0).fillna(0.0)
    return s


def _seconds(t: pd.Series) -> np.ndarray:
    return np.array([x.timestamp() for x in t], dtype=float)


class Clock:
    """Beobachtete Stunden einer Anlagenart bis zu einem Zeitpunkt."""

    def __init__(self, polls: pd.DataFrame):
        self.t = _seconds(polls["time"])
        self.h = np.concatenate([[0.0], polls["stunden"].to_numpy(dtype=float).cumsum()[:-1]]) if len(polls) else self.t

    def between(self, a, b):
        if not len(self.t):
            return np.zeros(np.broadcast(a, b).shape)
        return np.interp(b, self.t, self.h) - np.interp(a, self.t, self.h)


def unit_availability(out: pd.DataFrame, snaps: pd.DataFrame, units: pd.DataFrame, now: datetime) -> pd.DataFrame:
    """Je Anlage im Bestand: beobachtete und gestörte Stunden der letzten WINDOW_DAYS Tage."""
    t1 = now.timestamp()
    t0 = (now - timedelta(days=WINDOW_DAYS)).timestamp()
    parts = []
    for typ in TYPES:
        clock = Clock(good_polls(snaps, typ))
        u = units[(units["typ"] == typ) & (units["bestand"] == 1)].copy()
        seen = np.maximum(_seconds(store.parse_ts(u["first_seen"])), t0)
        u["beobachtet"] = clock.between(seen, np.full(len(u), t1))
        o = out[out["typ"] == typ]
        a = np.clip(_seconds(o["start"]), t0, t1)
        b = np.clip(_seconds(o["stop"].fillna(pd.Timestamp(now))), t0, t1)
        down = pd.Series(clock.between(a, b), index=o["id"]).groupby(level=0).sum()
        u["gestoert_h"] = u["id"].map(down).fillna(0.0).astype(float)
        parts.append(u)
    return pd.concat(parts, ignore_index=True)


def station_availability(ua: pd.DataFrame) -> pd.DataFrame:
    """Je Haltestelle: Anlagen, aktuelle Störungen und Verfügbarkeit (NaN ohne Anlagen oder Messzeit)."""
    rows = []
    for (hid, name), g in ua.groupby(["haltestelle_id", "haltestelle"]):
        row = {"haltestelle_id": hid, "haltestelle": name, "lat": g["lat"].mean(), "lng": g["lng"].mean()}
        for typ in TYPES:
            t = g[g["typ"] == typ]
            row[f"{typ}_n"], row[f"{typ}_defekt"] = len(t), int((t["status"] == "defekt").sum())
            seen = t["beobachtet"].sum()
            row[f"{typ}_verf"] = 1 - t["gestoert_h"].sum() / seen if seen > 0 else float("nan")
        seen = g["beobachtet"].sum()
        row["verf"] = 1 - g["gestoert_h"].sum() / seen if seen > 0 else float("nan")
        rows.append(row)
    cols = ["haltestelle_id", "haltestelle", "lat", "lng", *(f"{t}_{k}" for t in TYPES for k in ("n", "defekt", "verf")), "verf"]
    return pd.DataFrame(rows, columns=cols)


def _weighted(share: pd.Series, hours: pd.Series) -> float:
    if not len(share):
        return float("nan")
    return float(np.average(share, weights=hours)) if hours.sum() > 0 else float(share.mean())


def outage_share(snaps: pd.DataFrame, typ: str, since: datetime) -> float:
    """Mittlerer Anteil gestörter Anlagen, gewichtet nach beobachteter Zeit."""
    p = good_polls(snaps, typ)
    p = p[p["time"] >= since]
    return _weighted(p["gestoert"] / p["anlagen"], p["stunden"])


def daily(snaps: pd.DataFrame) -> pd.DataFrame:
    """Je Kalendertag: mittlerer Anteil gestörter Anlagen je Art und Zahl brauchbarer Abrufe."""
    cols = {}
    for typ in TYPES:
        p = good_polls(snaps, typ)
        p["tag"] = p["time"].dt.tz_convert(TZ).dt.date
        p["anteil"] = p["gestoert"] / p["anlagen"]
        cols[typ] = pd.Series({d: _weighted(g["anteil"], g["stunden"]) for d, g in p.groupby("tag")}, dtype=float)
        cols[f"{typ}_abrufe"] = p.groupby("tag").size()
    d = pd.DataFrame(cols).sort_index()
    for typ in TYPES:
        d[f"{typ}_abrufe"] = d[f"{typ}_abrufe"].fillna(0).astype(int)
    return d
