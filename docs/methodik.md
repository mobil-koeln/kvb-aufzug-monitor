# Methodik

## Die Quelle

Die KVB veröffentlicht zwei Feeds mit den Anlagen, die gerade gestört sind, und zwei mit dem Bestand:

| Feed | Inhalt | Abruf |
|---|---|---|
| `aufzugsstoerung` | gestörte Aufzüge | jeder Lauf |
| `fahrtreppenstoerung` | gestörte Fahrtreppen | jeder Lauf |
| `aufzuege`, `fahrtreppen` | alle Anlagen mit Kennung und Koordinate | einmal am Tag |
| `haltestellenbereiche` | Namen der Haltestellen | einmal am Tag |

Geprüft am 17. Dezember 2026:

* Der `timestamp` einer Störung ist der **Stand des Feeds, nicht der Beginn der Störung**. Alle Einträge tragen denselben Wert.
* Das Feld `Info` war bei allen Einträgen leer. Den Grund einer Störung kennt dieses Projekt also nicht.
* Die Kodierung wechselt je Feed zwischen UTF-8 und Latin-1. Beides wird erkannt.

## Beginn, Ende und Dauer

Jeder Abruf wird mit dem letzten brauchbaren Stand verglichen. Gespeichert werden nur Wechsel:

* **Beginn** ist der erste Abruf, in dem die Anlage als gestört gemeldet war.
* **Ende** ist der erste Abruf, in dem die Meldung fehlt.
* **Dauer** ist Ende minus Beginn.

Der wahre Zeitpunkt liegt jeweils zwischen diesem und dem Abruf davor. Beide stehen in den Daten. Bei 15 Minuten Abstand
ist die Dauer auf etwa 15 Minuten genau, nach einer Lücke entsprechend ungenauer. Eine Störung, die zwischen zwei Abrufen
beginnt und endet, bleibt unsichtbar.

War eine Anlage schon **beim ersten Abruf gestört**, ist der Beginn unbekannt. Die Dauer ist dann eine Untergrenze und trägt
„mindestens“ oder „≥“. In die typische Dauer (Median) gehen nur Störungen ein, deren Beginn und Ende beobachtet wurden. In den
ersten Wochen fehlen dort also lange Störungen, der Median fällt zu niedrig aus.

## Welche Abrufe zählen

Je Feed und Abruf gibt es einen Status. Nur `ok` verändert den Stand ([`collect.py`](../src/kvb_aufzug/collect.py)):

| Status | Bedeutung |
|---|---|
| `ok` | brauchbar |
| `fehler` | nicht erreichbar oder nicht lesbar |
| `veraltet` | Stand des Feeds ist älter als 90 Minuten |
| `unplausibel` | Zuletzt waren mindestens 10 Anlagen gestört, jetzt meldet der Feed keine einzige |

`fehler` kommt regelmäßig vor: Ein Teil der Runner von GitHub bekommt keine Verbindung zum Server der KVB (Beobachtung vom
17. Dezember 2026). README und Pipeline warnen deshalb erst nach zwei Stunden ohne brauchbaren Abruf.

Ein leerer Feed trägt keinen Zeitstempel. Friert der Aufzug-Feed in einem Moment ganz ohne Störung ein, fällt das nicht auf.

## Verfügbarkeit

`Verfügbarkeit = 1 − gestörte Stunden ÷ beobachtete Stunden`, für die letzten 30 Tage.

* Beobachtet ist die Zeit zwischen zwei brauchbaren Abrufen, wenn sie höchstens drei Stunden auseinanderliegen.
* Je Haltestelle werden die Stunden aller Anlagen addiert. Jede Anlage zählt gleich, egal wie wichtig ihr Weg ist.
* Die Auswertung erscheint erst ab 24 beobachteten Stunden.
* Anlagen, die nicht mehr im Bestand der KVB stehen, zählen nicht mit.

## Grenzen

* **Gemeldet ist nicht dasselbe wie gestört:** Meldet die KVB eine Störung zu spät oder gar nicht, fehlt sie auch hier.
* **Wartung zählt mit:** Der Feed unterscheidet nicht zwischen Defekt, Wartung und Sanierung.
* **Verfügbarkeit ist nicht Barrierefreiheit:** Ob eine Haltestelle stufenfrei erreichbar ist, hängt davon ab, welcher
  Aufzug gestört ist und ob es einen anderen Weg gibt.
* **Nur Anlagen der KVB:** Aufzüge der Deutschen Bahn, etwa an den Gleisen im Hauptbahnhof, fehlen.

## Grafiken

Alle Grafiken sind dunkle Karten im Stil von [kvb-rad-analyse](https://github.com/mobil-koeln/kvb-rad-analyse) und
[koeln-parkhaus-belegung](https://github.com/mobil-koeln/koeln-parkhaus-belegung), direkt als SVG geschrieben
([`charts.py`](../src/kvb_aufzug/charts.py)). In der Karte werden eng liegende Haltestellen leicht auseinandergeschoben,
damit jede Nummer lesbar bleibt.

Sie liegen nicht auf `main`, sondern im Branch `images`, als ein einziger Commit, den jeder Lauf ersetzt. Die README
verlinkt diesen Commit per SHA. Solche URLs ändern sich nie, GitHubs CDN kann also keine veraltete Grafik ausliefern, und
`main` wächst nicht mit den SVGs.
