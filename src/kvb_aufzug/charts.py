"""Grafiken für die README als handgeschriebene SVG-Karten im dunklen Kartenstil.

Jede Grafik ist eine abgerundete dunkle Karte mit Kopfzeile, großen Kennzahlen und dem Diagramm bzw. der
Karte darunter. Der Stil ist derselbe wie in mobil-koeln/kvb-rad-analyse.
"""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
import pandas as pd
import shapely

from . import geo
from .config import ROT

# Kartenstil, abgestimmt auf die Karten in messeb/bvb-forecast; Akzent ist Rot statt Gelb.
CARD, BORDER, PANEL = "#161B22", "#30363D", "#2A3038"
TEXT, TEXT2, MUTED, FAINT = "#FFFFFF", "#C9D1D9", "#9AA4B2", "#6E7681"
AVG = "#AEB7C2"
ROT_DUNKEL = "#B3172B"
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
LAT0 = 50.94
KX = math.cos(math.radians(LAT0))  # Längengrade sind in Köln kürzer als Breitengrade

_BASE = np.array([0x2A, 0x30, 0x38])  # „keine“: dunkles Panel-Grau der Karten
LINE = "#4A525C"     # Grenzen der Stadtteile auf dunklem Grund
_RED = np.array([int(ROT[i:i + 2], 16) for i in (1, 3, 5)])


# --- Grundbausteine -------------------------------------------------------------------------------

def de(x: float | None, nd: int = 0) -> str:
    """Deutsche Zahlenschreibweise: 12.345,6"""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def ramp(t: float) -> str:
    """Dunkelgrau (0, keine) bis Rot (1, die meisten)."""
    t = min(max(float(t), 0.0), 1.0)
    r, g, b = np.rint(_BASE + (_RED - _BASE) * t).astype(int)
    return f"#{r:02X}{g:02X}{b:02X}"


def _text(x, y, s, size, fill, weight="normal", anchor="start", spacing=0.0, extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}"{extra}>{escape(str(s))}</text>')


def _open(w: int, h: int, label: str) -> list[str]:
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">',
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{CARD}" stroke="{BORDER}"/>']


def _header(out: list[str], w: int, title: str, meta: str) -> None:
    out.append(f'<rect x="24" y="21" width="4" height="17" rx="2" fill="{ROT}"/>')
    out.append(_text(36, 35, title.upper(), 13, TEXT, "700", spacing=1.4))
    if meta:
        out.append(_text(w - 24, 35, meta.upper(), 11.5, MUTED, "600", "end", 1.1))


def _hero(out: list[str], x: float, value: str, label: str, size: float = 32, anchor="start",
          color: str = TEXT, y: float = 84) -> None:
    out.append(_text(x, y, value, size, color, "800", anchor))
    out.append(_text(x, y + 20, label, 12, MUTED, anchor=anchor))


def _write(out: list[str], path: Path) -> None:
    out.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def _nice(v: float) -> float:
    if not v or v <= 0 or math.isnan(v):
        return 1.0
    e = 10 ** math.floor(math.log10(v))
    for m in (1, 2, 2.5, 5, 10):
        if m * e >= v * 0.999:
            return m * e
    return 10 * e


def _bar(x: float, y: float, w: float, h: float, fill: str, r: float = 2.5) -> str:
    """Balken mit abgerundeter Oberkante, unten bündig an der Grundlinie."""
    if h <= 0:
        return ""
    r = min(r, h, w / 2)
    return (f'<path d="M{x:.1f},{y + h:.1f}V{y + r:.1f}Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f}'
            f'H{x + w - r:.1f}Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f}V{y + h:.1f}Z" fill="{fill}"/>')


def _empty(out: list[str], cx: float, cy: float, msg: str) -> None:
    out.append(_text(cx, cy, msg, 13, FAINT, "600", "middle"))


# --- Projektion und Pfade für Karten --------------------------------------------------------------

class _Proj:
    """Lineare Projektion lng/lat -> Pixel, passend in ein Rechteck (x0, y0, w, h)."""

    def __init__(self, bounds, x0: float, y0: float, w: float, h: float):
        minx, miny, maxx, maxy = bounds
        self.s = min(w / ((maxx - minx) * KX), h / (maxy - miny))
        self.minx, self.maxy = minx, maxy
        self.ox = x0 + (w - (maxx - minx) * KX * self.s) / 2
        self.oy = y0 + (h - (maxy - miny) * self.s) / 2

    def xy(self, lng, lat):
        return (self.ox + (np.asarray(lng) - self.minx) * KX * self.s,
                self.oy + (self.maxy - np.asarray(lat)) * self.s)


def _ring(coords, proj: _Proj) -> str:
    a = np.asarray(coords)[:, :2]
    x, y = proj.xy(a[:, 0], a[:, 1])
    pts, last = [], None
    for p in zip(np.round(x, 1), np.round(y, 1)):
        if p != last:
            pts.append(f"{p[0]:g},{p[1]:g}")
            last = p
    return "M" + " ".join(pts) + "Z" if len(pts) > 2 else ""


def _path(geom, proj: _Proj, simplify: float = 0.00012) -> str:
    g = geom.simplify(simplify, preserve_topology=True)
    out = []
    for p in getattr(g, "geoms", [g]):
        out.append(_ring(p.exterior.coords, proj))
        out.extend(_ring(r.coords, proj) for r in p.interiors)
    return "".join(out)


# --- Zahlen und Dauern ----------------------------------------------------------------------------

def pct(x: float | None, nd: int = 0) -> str:
    return "–" if x is None or math.isnan(x) else f"{de(x * 100, nd)} %"


def dauer(hours: float, mindestens: bool = False, kurz: bool = True) -> str:
    """45 Min., 31 Std. oder 12 Tage. Bei unbekanntem Beginn mit ≥ (kurz) bzw. „mindestens“."""
    if hours is None or math.isnan(hours):
        return "–"
    if hours < 1:
        s = f"{round(hours * 60)} Min."
    elif hours < 48:
        s = f"{de(hours)} Std."
    else:
        s = f"{de(hours / 24)} Tage"
    return (("≥ " if kurz else "mindestens ") if mindestens else "") + s


def _cut(s: str, n: int) -> str:
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"


# --- Auf einen Blick ------------------------------------------------------------------------------

AT_W, AT_H = 800, 236


def overview_card(path: Path, stand: str, cols: list[tuple[str, str]], strip: list[tuple[str, float, str]],
                  footer_left: str, footer_right: str) -> None:
    """Vier große Kennzahlen und ein Streifen mit laufenden und gestörten Anlagen."""
    out = _open(AT_W, AT_H, "Aufzüge und Fahrtreppen der KVB auf einen Blick: "
                + ", ".join(f"{lab} {val}" for val, lab in cols))
    _header(out, AT_W, "Aufzüge und Fahrtreppen · Köln", stand)
    cw = (AT_W - 48) / len(cols)
    for i, (value, label) in enumerate(cols):
        x = 24 + i * cw
        _hero(out, x, value, label, 30, y=90)
        if i:
            out.append(f'<line x1="{x - 14:.1f}" x2="{x - 14:.1f}" y1="60" y2="114" stroke="{PANEL}"/>')
    bx, by, bwid, bh, gap = 24, 138, AT_W - 48, 30, 3
    total = sum(s[1] for s in strip)
    out.append(f'<clipPath id="streifen"><rect x="{bx}" y="{by}" width="{bwid}" height="{bh}" rx="7"/></clipPath>')
    if total > 0:
        usable, x, labels = bwid - gap * (len(strip) - 1), bx, []
        out.append('<g clip-path="url(#streifen)">')
        for label, val, color in strip:
            w = usable * val / total
            out.append(f'<rect x="{x:.1f}" y="{by}" width="{w:.1f}" height="{bh}" fill="{color}"/>')
            if w >= 8 * len(label):
                labels.append(_text(x + w / 2, by + 20, label, 12.5, CARD if color == TEXT2 else TEXT, "700", "middle"))
            x += w + gap
        out.append("</g>")
        out.extend(labels)
    else:
        out.append(f'<rect x="{bx}" y="{by}" width="{bwid}" height="{bh}" rx="7" fill="{PANEL}"/>')
    out.append(_text(24, AT_H - 24, footer_left, 12, TEXT2))
    out.append(_text(AT_W - 24, AT_H - 24, footer_right, 12, MUTED, anchor="end"))
    _write(out, path)


# --- Karte ----------------------------------------------------------------------------------------

MAP_BOUNDS = (6.886, 50.911, 7.036, 51.0245)  # alle Haltestellen mit Anlagen außer Bensberg
MAP_BG = "#1C2129"


def _spread(pts: np.ndarray, dist: float, box: tuple[float, float, float, float], steps: int = 300) -> np.ndarray:
    """Schiebt Punkte, die sich überdecken würden, gerade so weit auseinander, dass jede Nummer lesbar ist."""
    p = pts.astype(float).copy()
    x0, y0, w, h = box
    for _ in range(steps):
        moved = False
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                d = p[j] - p[i]
                n = float(np.hypot(*d))
                if n < dist - 0.01:
                    u = d / n if n > 0 else np.array([1.0, 0.0])
                    p[i] -= u * (dist - n) / 2
                    p[j] += u * (dist - n) / 2
                    moved = True
        p[:, 0] = p[:, 0].clip(x0 + dist / 2, x0 + w - dist / 2)
        p[:, 1] = p[:, 1].clip(y0 + dist / 2, y0 + h - dist / 2)
        if not moved:
            break
    return p


def map_card(path: Path, stations: pd.DataFrame, meta: str) -> None:
    """Köln mit nummerierten Haltestellen, an denen etwas gestört ist; rechts dieselben Nummern mit Zahlen.

    stations: haltestelle, lat, lng, aufzug_n, aufzug_defekt, fahrtreppe_n, fahrtreppe_defekt – sortiert."""
    s = stations.assign(defekt=stations["aufzug_defekt"] + stations["fahrtreppe_defekt"],
                        n=stations["aufzug_n"] + stations["fahrtreppe_n"])
    minx, miny, maxx, maxy = MAP_BOUNDS
    s["drin"] = s["lng"].between(minx, maxx) & s["lat"].between(miny, maxy)
    bad, fine = s[s["defekt"] > 0].reset_index(drop=True), s[(s["defekt"] == 0) & s["drin"]]
    row_h = 20
    w, h = 800, max(600, 118 + row_h * len(bad))
    box = (18, 58, 452, h - 116)
    cy, cx = (miny + maxy) / 2, (minx + maxx) / 2
    scale = min(box[2] / ((maxx - minx) * KX), box[3] / (maxy - miny))
    half_w, half_h = box[2] / scale / KX / 2, box[3] / scale / 2
    view = (cx - half_w, cy - half_h, cx + half_w, cy + half_h)
    proj = _Proj(view, *box)
    out = _open(w, h, "Haltestellen mit gestörten Anlagen: " + (", ".join(
        f"{r.haltestelle} {r.defekt} von {r.n}" for r in bad.itertuples()) or "keine"))
    _header(out, w, "Was ist gerade gestört", meta)
    out.append(f'<clipPath id="karte"><rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" rx="10"/></clipPath>')
    out.append('<g clip-path="url(#karte)">')
    out.append(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" fill="{CARD}"/>')
    _, geoms = geo.load()
    window = shapely.box(*view)
    for g in geoms:
        part = g.intersection(window)
        for p in getattr(part, "geoms", [part]):
            if p.geom_type == "Polygon" and p.area > 0:
                out.append(f'<path d="{_path(p, proj, 0.00008)}" fill="{MAP_BG}" stroke="#333B45" stroke-width="0.8"/>')
    for r in fine.itertuples():
        x, y = (float(v) for v in proj.xy(r.lng, r.lat))
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{FAINT}"/>')
    on_map = bad[bad["drin"]]
    if len(on_map):
        x, y = proj.xy(on_map["lng"].to_numpy(), on_map["lat"].to_numpy())
        for i, (px, py) in zip(on_map.index, _spread(np.column_stack([x, y]), 21, box)):
            lift = bad.loc[i, "aufzug_defekt"] > 0
            out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9.5" fill="{ROT if lift else ROT_DUNKEL}" '
                       f'stroke="{TEXT if lift else CARD}" stroke-width="{2 if lift else 1}"/>')
            out.append(_text(px, py + 3.6, i + 1, 10, TEXT, "700", "middle"))
    out.append("</g>")
    ly = h - 24
    out.append(f'<circle cx="32" cy="{ly - 4}" r="6" fill="{ROT}" stroke="{TEXT}" stroke-width="2"/>')
    out.append(_text(45, ly, "auch Aufzug gestört", 11.5, TEXT2))
    out.append(f'<circle cx="178" cy="{ly - 4}" r="6" fill="{ROT_DUNKEL}"/>')
    out.append(_text(190, ly, "nur Fahrtreppen", 11.5, TEXT2))
    out.append(f'<circle cx="300" cy="{ly - 4}" r="4" fill="{FAINT}"/>')
    out.append(_text(311, ly, "alles in Betrieb", 11.5, TEXT2))

    x0, x1 = 494, 776
    out.append(_text(x0, 72, "HALTESTELLE", 11, MUTED, "700", spacing=1.1))
    out.append(_text(x1 - 62, 72, "AUFZUG", 11, MUTED, "700", "end", 1.1))
    out.append(_text(x1, 72, "TREPPE", 11, MUTED, "700", "end", 1.1))
    for i, r in enumerate(bad.itertuples(index=False)):
        y = 94 + i * row_h
        lift = r.aufzug_defekt > 0
        out.append(f'<circle cx="{x0 + 8}" cy="{y - 4}" r="8" fill="{ROT if lift else ROT_DUNKEL}"/>')
        out.append(_text(x0 + 8, y - 0.5, i + 1, 9.5, TEXT, "700", "middle"))
        out.append(_text(x0 + 24, y, _cut(r.haltestelle, 22) + ("" if r.drin else " *"), 12, TEXT2))
        for x, defekt, n in ((x1 - 62, r.aufzug_defekt, r.aufzug_n), (x1, r.fahrtreppe_defekt, r.fahrtreppe_n)):
            on = defekt > 0
            out.append(_text(x, y, f"{defekt}/{n}" if n else "–", 12, TEXT if on else FAINT, "700" if on else "normal", "end"))
    if bad.empty:
        _empty(out, (x0 + x1) / 2, 130, "Keine Störung gemeldet" if len(s) else "Noch keine Daten")
    if not bad["drin"].all():
        out.append(_text(x1, ly, "* außerhalb der Karte", 11.5, FAINT, anchor="end"))
    _write(out, path)


# --- Dauer ----------------------------------------------------------------------------------------

def duration_card(path: Path, sections: list[dict], meta: str) -> None:
    """Die längsten laufenden Störungen als waagerechte Balken, Aufzüge und Fahrtreppen getrennt.

    sections: dicts mit title, value, label, color und rows (name, stunden, mindestens)."""
    w, row_h = 800, 24
    h = 58 + sum(84 + row_h * max(len(s["rows"]), 1) + 14 for s in sections) + 30
    out = _open(w, h, "Längste laufende Störungen: " + "; ".join(
        f"{s['title']} " + (", ".join(f"{n} {dauer(d, m, False)}" for n, d, m in s["rows"]) or "keine") for s in sections))
    _header(out, w, "Wie lange dauert es", meta)
    longest = max([d for s in sections for _, d, _ in s["rows"]] + [0.0])
    top, bx, bmax = 58, 290, 390
    for k, s in enumerate(sections):
        if k:
            out.append(f'<line x1="24" x2="{w - 24}" y1="{top - 4}" y2="{top - 4}" stroke="{PANEL}"/>')
        out.append(_text(24, top + 24, s["title"].upper(), 12, MUTED, "700", spacing=1.1))
        out.append(_text(24, top + 56, s["value"], 24, TEXT, "800"))
        out.append(_text(w - 24, top + 54, s["label"], 12, MUTED, anchor="end"))
        y = top + 84
        for name, d, m in s["rows"]:
            bw = max(bmax * d / longest, 3) if longest else 3
            out.append(_text(24, y + 12, _cut(name, 38), 12, TEXT2))
            out.append(f'<rect x="{bx}" y="{y + 1}" width="{bw:.1f}" height="14" rx="3" fill="{s["color"]}"/>')
            out.append(_text(bx + bw + 8, y + 12, dauer(d, m), 12, TEXT, "700"))
            y += row_h
        if not s["rows"]:
            out.append(_text(24, y + 12, "Keine laufende Störung", 12, FAINT, "600"))
            y += row_h
        top = y + 14
    out.append(_text(24, h - 16, "≥ heißt: lief schon, als die Aufzeichnung begann. Der wahre Beginn liegt davor.", 11.5, FAINT))
    _write(out, path)


# --- Verfügbarkeit je Haltestelle -----------------------------------------------------------------

def stations_card(path: Path, rows: list[tuple[str, float, float]], meta: str, empty: str) -> None:
    """Haltestellen mit der niedrigsten Verfügbarkeit: je ein Balken für Aufzüge und Fahrtreppen."""
    w, row_h = 800, 28
    h = 108 + row_h * max(len(rows), 4) + 34
    out = _open(w, h, "Verfügbarkeit je Haltestelle: " + (", ".join(
        f"{n}: Aufzüge {pct(a)}, Fahrtreppen {pct(f)}" for n, a, f in rows) or empty))
    _header(out, w, "Verfügbarkeit je Haltestelle", meta)
    c1, c2, bw = 262, 530, 190
    out.append(_text(24, 78, "HALTESTELLE", 11, MUTED, "700", spacing=1.1))
    out.append(_text(c1, 78, "AUFZÜGE", 11, MUTED, "700", spacing=1.1))
    out.append(_text(c2, 78, "FAHRTREPPEN", 11, MUTED, "700", spacing=1.1))
    for i, (name, a, f) in enumerate(rows):
        y = 92 + i * row_h
        out.append(_text(24, y + 14, _cut(name, 30), 12.5, TEXT2))
        for x, v in ((c1, a), (c2, f)):
            if math.isnan(v):
                out.append(_text(x, y + 14, "keine vorhanden", 11.5, FAINT))
                continue
            out.append(f'<rect x="{x}" y="{y + 3}" width="{bw}" height="13" rx="3" fill="{ROT}"/>')
            if v > 0:
                out.append(f'<rect x="{x}" y="{y + 3}" width="{bw * v:.1f}" height="13" rx="3" fill="{TEXT2}"/>')
            out.append(_text(x + bw + 8, y + 14, pct(v), 12, TEXT, "700"))
    if not rows:
        _empty(out, w / 2, 92 + 2 * row_h, empty)
    ly = h - 16
    out.append(f'<rect x="24" y="{ly - 9}" width="10" height="10" rx="2" fill="{TEXT2}"/>')
    out.append(_text(40, ly, "in Betrieb", 11.5, TEXT2))
    out.append(f'<rect x="112" y="{ly - 9}" width="10" height="10" rx="2" fill="{ROT}"/>')
    out.append(_text(128, ly, "gestört", 11.5, TEXT2))
    out.append(_text(w - 24, ly, "Anteil der beobachteten Zeit, Mittel aller Anlagen der Haltestelle", 11.5, FAINT, anchor="end"))
    _write(out, path)


# --- Verlauf --------------------------------------------------------------------------------------

def daily_card(path: Path, rows: list[dict], days: list, meta: str) -> None:
    """Anteil gestörter Anlagen je Tag, höchstens 90 Tage; Aufzüge und Fahrtreppen untereinander.

    rows: dicts mit title, value, label und values (Anteil je Tag aus days)."""
    w, row_h, y_top = 800, 142, 58
    h = y_top + row_h * len(rows) + 50
    out = _open(w, h, f"Gestörte Anlagen je Tag an {len(days)} Tagen: " + ", ".join(f"{r['title']} {r['value']}" for r in rows))
    _header(out, w, "Verlauf", meta)
    x0, x1 = 286, w - 24
    n = len(days)
    step = (x1 - x0) / max(n, 14)
    bw = max(step - 3, 1.5)
    for k, r in enumerate(rows):
        top_y = y_top + k * row_h
        if k:
            out.append(f'<line x1="24" x2="{w - 24}" y1="{top_y}" y2="{top_y}" stroke="{PANEL}"/>')
        out.append(_text(24, top_y + 32, r["title"].upper(), 12, MUTED, "700", spacing=1.1))
        out.append(_text(24, top_y + 72, r["value"], 30, TEXT, "800"))
        out.append(_text(24, top_y + 93, r["label"], 12, MUTED))
        y0, y1 = top_y + 22, top_y + row_h - 16
        vals = [float(v) for v in r["values"]]
        top = _nice(max([v * 100 for v in vals if not math.isnan(v)] + [4.0]))
        for frac in (0, 0.5, 1):
            y = y1 - (y1 - y0) * frac
            out.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{PANEL}" stroke-width="1"/>')
            tick = top * frac
            out.append(_text(x0 - 8, y + 4, de(tick, 0 if float(tick).is_integer() else 1) + " %", 11, MUTED, anchor="end"))
        for i, v in enumerate(vals):
            if not math.isnan(v):
                bh = (y1 - y0) * v * 100 / top
                out.append(_bar(x0 + i * step + (step - bw) / 2, y1 - bh, bw, bh, ROT if i == n - 1 else ROT_DUNKEL))
        if not vals:
            _empty(out, (x0 + x1) / 2, (y0 + y1) / 2 + 4, "Noch keine Daten")
    every = max(1, math.ceil(n / 8))
    for i, d in enumerate(days):
        if (n - 1 - i) % every == 0:
            out.append(_text(x0 + (i + 0.5) * step, y_top + row_h * len(rows) + 2, f"{d.day}.{d.month}.", 11, MUTED, anchor="middle"))
    out.append(_text(24, h - 14, "Mittlerer Anteil gestörter Anlagen je Tag, höchstens 90 Tage; hellrot ist der laufende Tag.", 11.5, FAINT))
    _write(out, path)
