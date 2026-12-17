"""Ein Abruf: Störungen laden, mit dem letzten Stand vergleichen, Wechsel speichern."""

from __future__ import annotations

import sys
from collections.abc import Callable
from datetime import datetime, timedelta, timezone

import pandas as pd

from . import feed, store
from .config import ALERT_HOURS, IMPLAUSIBLE_DROP, STATIONS_FEED, TYPES, TZ

Fetch = Callable[[str], bytes]
STATUS_TEXT = {"veraltet": "Feed ist eingefroren", "unplausibel": "Feed meldet plötzlich keine Störung mehr",
               "fehler": "Feed nicht abrufbar oder nicht lesbar"}


def _warn(msg: str) -> None:
    print(f"::warning::{msg}", file=sys.stderr)


def refresh_inventory(units: pd.DataFrame, fetch: Fetch, now_s: str) -> pd.DataFrame:
    """Gleicht den Bestand ab. Verschwundene Anlagen bleiben mit bestand=0 erhalten."""
    names = feed.parse_stations(fetch(STATIONS_FEED))
    inventory = pd.concat([feed.parse_inventory(fetch(inv)).assign(typ=typ) for typ, (_, inv, *_) in TYPES.items()])
    known = {(u.typ, u.id): u for u in units.itertuples()}
    rows = {}
    for u in inventory.itertuples():
        old = known.get((u.typ, u.id))
        rows[u.typ, u.id] = {
            "typ": u.typ, "id": u.id, "haltestelle_id": u.haltestelle_id,
            "haltestelle": names.get(u.haltestelle_id) or u.kurz or u.id, "lat": u.lat, "lng": u.lng,
            "bestand": 1, "status": old.status if old else "ok", "first_seen": old.first_seen if old else now_s,
        }
    for key, u in known.items():
        if key not in rows:
            rows[key] = {**u._asdict(), "bestand": int(u.status == "defekt")}
    return pd.DataFrame(rows.values())[store.UNIT_COLUMNS]


def _add_unknown(units: pd.DataFrame, broken: pd.DataFrame, typ: str, now_s: str) -> pd.DataFrame:
    """Gestörte Anlagen, die im Bestand (noch) fehlen."""
    new = broken[~broken["id"].isin(units.loc[units["typ"] == typ, "id"])]
    if new.empty:
        return units
    names = dict(zip(units["haltestelle_id"], units["haltestelle"]))
    station = [names.get(h) or k or i for h, k, i in zip(new["haltestelle_id"], new["kurz"], new["id"])]
    new = new.assign(typ=typ, haltestelle=station, bestand=1, status="ok", first_seen=now_s)
    return pd.concat([units, new[store.UNIT_COLUMNS]], ignore_index=True)


def run(now: datetime | None = None, fetch: Fetch = feed.fetch) -> list[dict]:
    """Macht einen Abruf und liefert je Anlagenart eine Zeile für das Log snapshots."""
    now = (now or datetime.now(timezone.utc)).replace(second=0, microsecond=0)
    now_s = store.fmt_ts(now)
    meta = store.load_meta()
    if meta.get("last_run", "") >= now_s:
        raise RuntimeError(f"Für {now_s} gibt es schon einen Abruf")
    units = store.load_units()

    # Der Bestand ändert sich selten: einmal am Tag genügt.
    day = now.astimezone(TZ).strftime("%Y-%m-%d")
    if units.empty or meta.get("inventory_day") != day:
        try:
            units = refresh_inventory(units, fetch, now_s)
            meta["inventory_day"] = day
        except feed.FeedError as e:
            if units.empty:
                raise
            _warn(f"Bestand nicht aktualisiert: {e}")

    last_ok = meta.setdefault("last_ok", {})
    changes, snaps = [], []
    for typ, (outage_feed, *_) in TYPES.items():
        snap = {"ts": now_s, "typ": typ, "feed_ts": "", "status": "ok"}
        was = set(units.loc[(units["typ"] == typ) & (units["status"] == "defekt"), "id"])
        try:
            out = feed.parse_outages(fetch(outage_feed))
            snap["feed_ts"] = store.fmt_ts(out.feed_time)
            if out.stale(now):
                snap["status"] = "veraltet"
            elif out.units.empty and len(was) >= IMPLAUSIBLE_DROP:
                snap["status"] = "unplausibel"
        except feed.FeedError as e:
            _warn(str(e))
            snap["status"] = "fehler"

        # Ein unbrauchbarer Abruf ändert nichts: Sonst sähe ein Ausfall des Feeds wie eine Reparatur aus.
        if snap["status"] == "ok":
            units = _add_unknown(units, out.units, typ, now_s)
            broken = set(out.units["id"])
            for status, ids in (("defekt", broken - was), ("ok", was - broken)):
                changes += [{"ts": now_s, "vorher": last_ok.get(typ, ""), "typ": typ, "id": i, "status": status}
                            for i in sorted(ids)]
                units.loc[(units["typ"] == typ) & units["id"].isin(ids), "status"] = status
            last_ok[typ] = now_s
        mine = units[(units["typ"] == typ) & (units["bestand"] == 1)]
        snap |= {"anlagen": len(mine), "gestoert": int((mine["status"] == "defekt").sum())}
        snaps.append(snap)

    store.append("wechsel", changes, now)
    store.append("snapshots", snaps, now)
    store.save_units(units)
    store.compress_closed_months(now)
    meta["last_run"] = now_s
    store.save_meta(meta)
    return snaps


def problems(snaps: pd.DataFrame) -> list[str]:
    """Feeds, die seit mehr als ALERT_HOURS Stunden keinen brauchbaren Abruf hatten, mit Grund."""
    out = []
    for typ, g in snaps.groupby("typ"):
        g = g.sort_values("ts")
        good = g.loc[g["status"] == "ok", "ts"]
        last = store.parse_ts(g["ts"]).iloc[-1]
        since = store.parse_ts(good).iloc[-1] if len(good) else None
        if since is None or last - since > timedelta(hours=ALERT_HOURS):
            seit = f"seit {since.tz_convert(TZ):%d.%m.%Y, %H:%M} Uhr" if since is not None else "seit Beginn"
            out.append(f"{TYPES[typ][3]}: {seit} kein brauchbarer Abruf ({STATUS_TEXT[g['status'].iloc[-1]]})")
    return out


def health() -> str | None:
    """Fehlertext, wenn ein Feed schon länger unbrauchbar ist, sonst None."""
    snaps = store.read_log("snapshots")
    return "; ".join(problems(snaps)) or None if len(snaps) else "Noch kein Abruf gespeichert"
