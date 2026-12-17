# Datenablage

Alle Daten liegen als CSV in [`data/`](../data). Zeitstempel sind **UTC** im Format `2026-12-17T19:18Z` (minutengenau).
Koordinaten sind WGS 84 mit fünf Nachkommastellen (etwa 1 m).

Monatsdateien werden nur um Zeilen ergänzt. Abgeschlossene Monate werden zu `YYYY-MM.csv.gz` komprimiert. pandas, DuckDB
und R lesen beide Formate direkt:

```sql
-- DuckDB: Haltestellen mit den meisten Aufzugstörungen
SELECT haltestelle, count(*) AS stoerungen, round(median(dauer_h), 1) AS median_h
FROM read_csv('data/stoerungen.csv')
WHERE typ = 'aufzug'
GROUP BY haltestelle ORDER BY stoerungen DESC;
```

## Dateien

### `data/stoerungen.csv` – Störungen

Eine Zeile je Störung, älteste zuerst. Aus `data/wechsel/` abgeleitet und bei jedem Lauf neu geschrieben.

| Spalte | Bedeutung |
|---|---|
| `typ` | `aufzug` oder `fahrtreppe` |
| `id` | Kennung der Anlage bei der KVB |
| `haltestelle` | Name der Haltestelle |
| `beginn` | erster Abruf mit der Störung |
| `beginn_nach` | letzter brauchbarer Abruf davor; **leer, wenn die Anlage schon beim ersten Abruf gestört war** |
| `ende` | erster Abruf ohne die Störung; leer, solange sie läuft |
| `ende_nach` | letzter brauchbarer Abruf davor |
| `dauer_h` | Stunden zwischen `beginn` und `ende`; ohne `beginn_nach` eine Untergrenze |

### `data/wechsel/YYYY-MM.csv` – Statuswechsel

Grundlage aller Auswertungen. Eine Zeile je Wechsel. Monat = Monat des Abrufs in Berliner Zeit.

| Spalte | Bedeutung |
|---|---|
| `ts` | Zeitpunkt des Abrufs |
| `vorher` | letzter brauchbarer Abruf davor, leer beim allerersten |
| `typ`, `id` | Anlage |
| `status` | neuer Zustand: `defekt` (Störung gemeldet) oder `ok` |

### `data/snapshots/YYYY-MM.csv` – Abrufe

Eine Zeile je Abruf und Anlagenart.

| Spalte | Bedeutung |
|---|---|
| `ts`, `typ` | Zeitpunkt des Abrufs und Anlagenart |
| `feed_ts` | Stand laut Feed, leer ohne Störungen oder bei Fehlern |
| `status` | `ok`, `fehler`, `veraltet` oder `unplausibel`, siehe [Methodik](methodik.md#welche-abrufe-zählen) |
| `anlagen`, `gestoert` | Anlagen im Bestand und davon gestörte; bei unbrauchbaren Abrufen der letzte bekannte Stand |

### `data/current/anlagen.csv` – Anlagen und aktueller Status

`typ`, `id`, `haltestelle_id` und `haltestelle`, `lat`, `lng`, `bestand` (1 = im Bestand der KVB, 0 = nicht mehr gelistet),
`status` und `first_seen` (erster Abruf mit dieser Anlage).

### `data/geo/stadtteile.geojson` – Stadtteile

Die 86 Kölner Stadtteile, leicht vereinfacht (etwa 3 m Toleranz). Quelle: Geoportal der Stadt Köln, Dienst
*Basiskarten/kgg*, Ebene 3 *Stadtteil*. Neu laden mit `make geo`.

### `data/state/meta.json`

`last_run` (letzter Abruf), `last_ok` (letzter brauchbarer Abruf je Anlagenart) und `inventory_day` (letzter Abgleich des
Bestands).
