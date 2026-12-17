"""Erzeugt Grafiken, data/stoerungen.csv und die generierten Blöcke der README."""

from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

import pandas as pd

from . import charts, stats, store
from .charts import dauer, de, pct
from .collect import STATUS_TEXT
from .config import MIN_OBSERVED_HOURS, TYPES, TZ, WINDOW_DAYS, images_dir, root

RAW = "https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/"
_IMG_SRC = re.compile(r'src="(?:docs/images/|' + re.escape(RAW) + r'[0-9a-f]{40}/docs/images/)([\w.-]+\.(?:svg|png))"')


def when(ts) -> str:
    if ts is None or pd.isna(ts):
        return "noch kein Abruf"
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{t.day}. {stats.MONATE[t.month - 1]} {t.year}, {t:%H:%M} Uhr"


def short_when(ts) -> str:
    """Kurzer Stand für Kartenköpfe: 12. Dez 2026 · 07:37 Uhr"""
    if ts is None or pd.isna(ts):
        return "noch kein Abruf"
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{t.day}. {stats.MONATE[t.month - 1][:3]} {t.year} · {t:%H:%M} Uhr"


def day_time(ts) -> str:
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{stats.WOCHENTAGE[t.weekday()]} {t.day}.{t.month}., {t:%H:%M} Uhr"


def pin_images(text: str, sha: str) -> str:
    """Verlinkt jedes Bild der README auf einen festen Commit im Branch images:
    raw.githubusercontent.com/…/<sha>/docs/images/x.svg.

    Eine URL mit Commit-SHA ändert sich nie, GitHubs CDN kann also weder eine alte Grafik noch ein
    404 ausliefern. Unter …/main/… cacht das CDN bis zu fünf Minuten."""
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError(f"keine Commit-SHA: {sha!r}")
    return _IMG_SRC.sub(lambda m: f'src="{RAW}{sha}/docs/images/{m.group(1)}"', text)


def replace_block(text: str, name: str, body: str) -> str:
    pat = re.compile(rf"(<!-- generated:{name} -->).*?(<!-- /generated:{name} -->)", re.S)
    if not pat.search(text):
        raise KeyError(f"Block {name} fehlt in README.md")
    return pat.sub(lambda m: m.group(1) + "\n" + body.strip("\n") + "\n" + m.group(2), text)


def badge(label: str, message: str, color: str = "E2001A") -> str:
    def esc(s: str) -> str:
        return quote(s.replace("-", "--").replace("_", "__"), safe="")

    return (f'<img src="https://img.shields.io/badge/{esc(label)}-{esc(message)}-{color}'
            f'?style=for-the-badge&labelColor=111111" alt="{label}: {message}">')


def table(rows: list[tuple], headers: list[str], align: str) -> str:
    sep = {"l": ":---", "r": "---:"}
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(sep[a] for a in align) + " |"]
    lines += ["| " + " | ".join(str(v).replace("|", "\\|") for v in row) + " |" for row in rows]
    return "\n".join(lines)


def _running_table(o: pd.DataFrame, typ: str) -> str:
    if o.empty:
        return f"_Zurzeit ist keine Störung an {'Aufzügen' if typ == 'aufzug' else 'Fahrtreppen'} gemeldet._"
    return table([(r.haltestelle, f"`{r.id}`", ("vor " if r.mindestens else "") + day_time(r.start),
                   dauer(r.laeuft_h, r.mindestens, kurz=False)) for r in o.itertuples()],
                 ["Haltestelle", TYPES[typ][2], "gestört seit", "Dauer bisher"], "lllr")


def build(now: datetime | None = None) -> None:
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=TZ)
    img = images_dir()
    units, snaps = store.load_units(), store.read_log("snapshots")
    out = stats.outages(store.read_log("wechsel"), units)
    if len(snaps):
        store.save_outages(out)
    stand = store.parse_ts(snaps["ts"]).max() if len(snaps) else None
    until = stand if stand is not None else pd.Timestamp(now)  # bis hier reicht das Wissen über laufende Störungen
    kurz = f"Stand {short_when(stand)}"
    blocks: dict[str, str] = {}

    stock = units[units["bestand"] == 1]
    n = {t: int((stock["typ"] == t).sum()) for t in TYPES}
    bad = {t: int(((stock["typ"] == t) & (stock["status"] == "defekt")).sum()) for t in TYPES}
    running = out[out["offen"]].copy()
    running["laeuft_h"] = (until - running["start"]).dt.total_seconds() / 3600
    running = running.sort_values(["laeuft_h", "haltestelle", "id"], ascending=[False, True, True])
    done = out[~out["offen"] & ~out["mindestens"]]  # nur Störungen mit beobachtetem Beginn und Ende

    since = until - timedelta(days=WINDOW_DAYS)
    days = stats.daily(snaps)
    n_days = len(days)
    zeitraum = f"{min(n_days, WINDOW_DAYS)} {'Tag' if n_days == 1 else 'Tage'}"
    avail = {t: 1 - stats.outage_share(snaps, t, since) for t in TYPES}

    # --- Stand ---------------------------------------------------------------
    blocks["lastrun"] = ('<p align="center">' + badge("Stand", when(stand)) + " "
                         + " ".join(badge(f"{TYPES[t][3]} gestört", f"{bad[t]} von {n[t]}", "333333") for t in TYPES) + "</p>")
    last = snaps[snaps["ts"] == snaps["ts"].max()] if len(snaps) else snaps
    for s in last.itertuples():
        if s.status != "ok":
            blocks["lastrun"] += (f"\n\n> [!WARNING]\n> {TYPES[s.typ][3]}: {STATUS_TEXT[s.status]}. "
                                  "Gezeigt wird der letzte brauchbare Stand.")

    longest = running[running["typ"] == "aufzug"].head(1)
    cols = [(f"{bad[t]} von {n[t]}", f"{TYPES[t][3]} gestört") for t in TYPES]
    cols += [(pct(avail["aufzug"], 1), f"Aufzüge verfügbar (Ø {zeitraum})" if n_days else "Aufzüge verfügbar"),
             (dauer(longest["laeuft_h"].iloc[0], longest["mindestens"].iloc[0]) if len(longest) else "–",
              "längste Aufzugstörung")]
    ok, nok = sum(n.values()) - sum(bad.values()), sum(bad.values())
    charts.overview_card(
        img / "auf-einen-blick.svg", kurz, cols,
        [(f"gestört {nok}", nok, charts.ROT), (f"in Betrieb {ok}", ok, charts.TEXT2)],
        ("Aufzug gestört: " + ", ".join(dict.fromkeys(running[running["typ"] == "aufzug"]["haltestelle"].head(4)))
         if len(longest) else ("Alle Aufzüge in Betrieb" if n["aufzug"] else "Noch keine Daten")),
        f"{stock['haltestelle_id'].nunique()} Haltestellen",
    )
    begin = f" ({when(store.parse_ts(snaps['ts']).min()).split(',')[0]})" if len(snaps) else ""
    blocks["kennzahlen"] = table(
        [row for t in TYPES for row in (
            (f"{TYPES[t][3]} gestört", f"{bad[t]} von {n[t]}"),
            (f"{TYPES[t][3]} verfügbar, Ø der letzten {WINDOW_DAYS} Tage", pct(avail[t], 1)),
            (f"Beendete Störungen an {'Aufzügen' if t == 'aufzug' else 'Fahrtreppen'} seit Beginn",
             de(int((~out["offen"] & (out["typ"] == t)).sum()))),
            ("… typische Dauer (Median)", dauer(float(done[done["typ"] == t]["dauer_h"].median()))),
        )] + [("Haltestellen mit Aufzug oder Fahrtreppe", de(stock["haltestelle_id"].nunique())),
              (f"Abrufe seit Beginn{begin}", de(snaps["ts"].nunique()))],
        ["Kennzahl", "Wert"], "lr",
    )

    # --- Was ist gerade gestört ------------------------------------------------
    ua = stats.unit_availability(out, snaps, units, until)
    st = stats.station_availability(ua)
    st["defekt"] = st["aufzug_defekt"] + st["fahrtreppe_defekt"]
    charts.map_card(img / "karte.svg", st.sort_values(["aufzug_defekt", "defekt", "haltestelle"], ascending=[False, False, True]), kurz)
    for t in TYPES:
        blocks[f"{t}-gestoert"] = _running_table(running[running["typ"] == t], t)

    # --- Dauer ------------------------------------------------------------------
    sections = []
    for t, limit, color in (("aufzug", 8, charts.ROT), ("fahrtreppe", 8, charts.ROT_DUNKEL)):
        d, r = done[done["typ"] == t], running[running["typ"] == t].head(limit)
        sections.append(dict(
            title=TYPES[t][3], color=color,
            value=f"typisch {dauer(float(d['dauer_h'].median()))}" if len(d) else "typisch –",
            label=f"Median aus {de(len(d))} beendeten Störungen" if len(d) else "noch keine vollständig beobachtete Störung",
            rows=[(f"{x.haltestelle} ({x.id})", x.laeuft_h, x.mindestens) for x in r.itertuples()]))
    charts.duration_card(img / "dauer.svg", sections, kurz)
    ended = out[~out["offen"]].sort_values(["stop", "haltestelle"], ascending=[False, True]).head(20)
    blocks["beendet"] = table(
        [(TYPES[r.typ][2], r.haltestelle, f"`{r.id}`", day_time(r.stop), dauer(r.dauer_h, r.mindestens, kurz=False))
         for r in ended.itertuples()], ["Anlage", "Haltestelle", "Kennung", "wieder in Betrieb", "Dauer"], "llllr",
    ) if len(ended) else "_Noch keine beendete Störung aufgezeichnet._"

    # --- Verfügbarkeit ----------------------------------------------------------
    enough = len(ua) > 0 and ua["beobachtet"].max() >= MIN_OBSERVED_HOURS
    ranked = st.sort_values(["verf", "haltestelle"])
    worst = ranked[ranked["verf"] < 1].head(12) if enough else ranked.head(0)
    charts.stations_card(
        img / "verfuegbarkeit.svg", [(r.haltestelle, r.aufzug_verf, r.fahrtreppe_verf) for r in worst.itertuples()],
        f"Letzte {zeitraum}" if enough and n_days > 1 else kurz,
        "Alle Anlagen durchgehend in Betrieb" if enough else f"Auswertung ab {MIN_OBSERVED_HOURS} Stunden Messzeit")
    blocks["verfuegbarkeit"] = table(
        [(r.haltestelle, r.aufzug_n or "–", pct(r.aufzug_verf, 1), r.fahrtreppe_n or "–", pct(r.fahrtreppe_verf, 1))
         for r in ranked.itertuples()],
        ["Haltestelle", "Aufzüge", "verfügbar", "Fahrtreppen", "verfügbar"], "lrrrr",
    ) if enough else f"_Auswertung ab {MIN_OBSERVED_HOURS} Stunden Messzeit._"

    # --- Verlauf ----------------------------------------------------------------
    d90 = days.tail(90)
    charts.daily_card(img / "verlauf.svg", [
        dict(title=TYPES[t][3], value=pct(1 - avail[t], 1), label=f"im Mittel gestört (Ø {zeitraum})" if n_days else "noch keine Daten",
             values=d90[t].tolist()) for t in TYPES], list(d90.index), kurz)
    blocks["verlauf"] = table(
        [(f"{stats.WOCHENTAGE[r.Index.weekday()]} {r.Index.day}.{r.Index.month}.", pct(r.aufzug, 1), pct(r.fahrtreppe, 1),
          max(r.aufzug_abrufe, r.fahrtreppe_abrufe)) for r in days.tail(14).iloc[::-1].itertuples()],
        ["Tag", "Aufzüge gestört", "Fahrtreppen gestört", "Abrufe"], "lrrr",
    ) if n_days else "_Noch keine Daten._"

    readme = root() / "README.md"
    text = readme.read_text(encoding="utf-8")
    for key, body in blocks.items():
        text = replace_block(text, key, body)
    readme.write_text(text, encoding="utf-8")
