"""Social-Preview-Bild für GitHub (1280 × 640 px), Aufbau wie in den anderen mobil-koeln-Projekten."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import PathPatch  # noqa: E402
from matplotlib.path import Path as MplPath  # noqa: E402

from . import geo, store  # noqa: E402
from .charts import CARD, FAINT, KX, MUTED, PANEL, TEXT, TEXT2  # noqa: E402
from .config import ROT, root  # noqa: E402

W, H = 1280, 640
MAP_BOX = (775, 102, 1195, 537)  # Pixel (links, oben, rechts, unten): dieselbe Fläche wie bei kvb-rad-analyse


def build(path: Path | None = None) -> Path:
    path = path or root() / "docs" / "social.png"
    u = store.load_units()
    st = u.assign(defekt=u["status"] == "defekt").groupby("haltestelle_id").agg(
        lat=("lat", "mean"), lng=("lng", "mean"), defekt=("defekt", "any"))
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=CARD)
    bar = fig.add_axes([0, 0, 0.012, 1])  # roter Balken links
    bar.set_axis_off()
    bar.add_patch(plt.Rectangle((0, 0), 1, 1, color=ROT, transform=bar.transAxes))

    # Textblock kompakt und vertikal mittig: GitHub schneidet das Bild oben und unten ab.
    x, top = 0.06, 0.75
    fig.text(x, top, "KVB-Aufzug-Monitor", fontsize=39, fontweight="bold", color=TEXT, va="top")
    fig.text(x, top - 0.105, "Köln", fontsize=40, fontweight="bold", color=ROT, va="top")
    for text, color, dy in [
        ("Welche Aufzüge und Fahrtreppen sind", TEXT2, 0.0),
        ("gestört, und wie lange schon?", TEXT2, 0.048),
        ("Offene Daten · inoffiziell", MUTED, 0.115),
    ]:
        fig.text(x, top - 0.26 - dy, text, fontsize=17, color=color, va="top")
    fig.text(x, 0.235, "github.com/mobil-koeln/kvb-aufzug-monitor", fontsize=13, color=MUTED, va="bottom")

    outline = geo.city_outline()
    minx, miny, maxx, maxy = outline.bounds
    left, upper, right, lower = MAP_BOX
    scale = min((right - left) / ((maxx - minx) * KX), (lower - upper) / (maxy - miny))  # Pixel je Breitengrad
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    x0 = (minx + maxx) / 2 - (left + right) / 2 / scale / KX
    y0 = (miny + maxy) / 2 - (H - (upper + lower) / 2) / scale
    shape = MplPath.make_compound_path(*[MplPath(np.asarray(p.exterior.coords)[:, :2], closed=True) for p in outline.geoms])
    patch = PathPatch(shape, facecolor=PANEL, edgecolor=TEXT2, linewidth=1.4)
    ax.add_patch(patch)
    for broken, size, color in ((False, 34, FAINT), (True, 80, ROT)):
        s = st[st["defekt"] == broken]
        ax.scatter(s["lng"], s["lat"], s=size, c=color, edgecolors=CARD, linewidths=1, zorder=3 + broken).set_clip_path(patch)
    ax.set_xlim(x0, x0 + W / scale / KX)
    ax.set_ylim(y0, y0 + H / scale)

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, format="png", dpi=100, facecolor=CARD)
    plt.close(fig)
    return path
