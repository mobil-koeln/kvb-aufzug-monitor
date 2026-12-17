# Copilot Instructions

Offenes Datenprodukt: Python liest alle 15 Minuten, welche Aufzüge und Fahrtreppen der KVB gestört sind, speichert jeden
Wechsel in CSV-Dateien und erzeugt SVG-Grafiken und README-Blöcke.

## Stack

Python 3.13, uv, pandas, shapely, requests, pytest. matplotlib nur für `docs/social.png`.

## Aufbau

`feed.py` (abrufen, parsen) → `collect.py` (vergleichen, speichern) → `stats.py` (rechnen) → `charts.py` + `report.py`
(ausgeben). `store.py` kennt die Dateiformate, `config.py` alle Schwellenwerte.

## Regeln

- `data/`, `docs/images/` und die `generated:`-Blöcke der README sind erzeugt. Nie von Hand ändern.
- Ein unbrauchbarer Abruf darf nie einen Status ändern, sonst sieht ein Ausfall des Feeds wie eine Reparatur aus.
- Der `timestamp` im Feed ist der Stand des Feeds, nicht der Beginn der Störung.
- Dauern ohne beobachteten Beginn immer als Untergrenze kennzeichnen (`mindestens`).
- Texte, Docstrings und Kommentare auf Deutsch, sachlich und ohne Schuldzuweisung. Zahlen mit `charts.de()`, `charts.pct()`
  und `charts.dauer()` formatieren.
- Gespeicherte Zeiten sind UTC, Tage in Auswertungen Europe/Berlin.
- Keine Feeds der KVB im Original ablegen, kein KVB-Logo verwenden.
- Grafiken und Bericht müssen auch ganz ohne Daten funktionieren.

Tests: `make test`
