"""Kommandozeile: uv run kvb-aufzug <befehl>."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime


def cmd_geo(_):
    from . import geo

    print(f"{geo.download()} Stadtteile gespeichert: {geo.geo_path()}")


def cmd_collect(_):
    from . import collect
    from .config import TYPES

    for s in collect.run():
        print(f"{s['ts']}: {s['gestoert']} von {s['anlagen']} {TYPES[s['typ']][3]} gestört (Feed: {s['status']})")


def cmd_report(args):
    from . import report

    report.build(now=datetime.fromisoformat(args.now) if args.now else None)
    print("README.md, data/stoerungen.csv und docs/images aktualisiert")


def cmd_health(_):
    from . import collect

    problem = collect.health()
    if problem:
        print(f"::error::{problem}")
        return 1
    print("Beide Feeds liefern brauchbare Daten")
    return 0


def cmd_social(_):
    from . import social

    print(f"Social-Preview gespeichert: {social.build()}")


def cmd_pin_images(args):
    from . import report
    from .config import root

    readme = root() / "README.md"
    readme.write_text(report.pin_images(readme.read_text(encoding="utf-8"), args.sha), encoding="utf-8")
    print(f"README-Bilder auf Commit {args.sha[:10]} gesetzt")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="kvb-aufzug", description="Störungen an Aufzügen und Fahrtreppen der KVB")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("geo", help="Stadtteile vom Geoportal Köln laden").set_defaults(func=cmd_geo)
    sub.add_parser("collect", help="Feeds abrufen und Historie fortschreiben").set_defaults(func=cmd_collect)
    r = sub.add_parser("report", help="Statistiken, Grafiken und README erzeugen")
    r.add_argument("--now", help="Stichzeitpunkt (ISO, Standard: jetzt)")
    r.set_defaults(func=cmd_report)
    sub.add_parser("health", help="Fehlercode 1, wenn ein Feed schon länger unbrauchbar ist").set_defaults(func=cmd_health)
    sub.add_parser("social", help="Social-Preview-Bild für GitHub erzeugen").set_defaults(func=cmd_social)
    pi = sub.add_parser("pin-images", help="README-Bilder auf einen Commit im Branch images verlinken")
    pi.add_argument("sha", help="Commit-SHA im Branch images")
    pi.set_defaults(func=cmd_pin_images)
    args = p.parse_args(argv)
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
