# KVB-Aufzug-Monitor · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-2.%20Januar%202027%2C%2009%3A07%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 2. Januar 2027, 09:07 Uhr"> <img src="https://img.shields.io/badge/Aufz%C3%BCge%20gest%C3%B6rt-5%20von%2065-333333?style=for-the-badge&labelColor=111111" alt="Aufzüge gestört: 5 von 65"> <img src="https://img.shields.io/badge/Fahrtreppen%20gest%C3%B6rt-45%20von%20264-333333?style=for-the-badge&labelColor=111111" alt="Fahrtreppen gestört: 45 von 264"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **Aufzügen und Fahrtreppen der KVB in Köln**. Die KVB veröffentlicht, welche Anlagen
*jetzt* gestört sind. Läuft eine Anlage wieder, verschwindet die Meldung. Diese Pipeline schreibt mit, **wann eine
Störung beginnt und wie lange sie dauert**, und erzeugt diese Seite neu.

* **Was gerade gestört ist:** alle gemeldeten Aufzüge und Fahrtreppen, als Karte und Tabelle.
* **Wie lange es dauert:** die längsten laufenden Störungen und die typische Dauer.
* **Wie zuverlässig es ist:** Verfügbarkeit je Haltestelle in den letzten 30 Tagen.
* **Offene Historie:** jede Störung mit Beginn, Ende und Dauer als CSV in [`data/`](data).

> [!IMPORTANT]
> **Inoffiziell.** Dieses Projekt ist privat und gehört nicht zur KVB. Verlass dich für eine Fahrt nicht allein auf diese
> Seite: Sie kann veraltet sein. Den aktuellen Stand gibt es bei der [KVB](https://www.kvb.koeln/).

<p align="center"><a href="https://to.messeb.com/contact"><img src="https://img.shields.io/badge/-messingfeld-0A66C2?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0yMC40NDcgMjAuNDUyaC0zLjU1NHYtNS41NjljMC0xLjMyOC0uMDI3LTMuMDM3LTEuODUyLTMuMDM3LTEuODUzIDAtMi4xMzYgMS40NDUtMi4xMzYgMi45Mzl2NS42NjdIOS4zNTFWOWgzLjQxNHYxLjU2MWguMDQ2Yy40NzctLjkgMS42MzctMS44NSAzLjM3LTEuODUgMy42MDEgMCA0LjI2NyAyLjM3IDQuMjY3IDUuNDU1djYuMjg2ek01LjMzNyA3LjQzM2EyLjA2MiAyLjA2MiAwIDEgMSAwLTQuMTI1IDIuMDYyIDIuMDYyIDAgMCAxIDAgNC4xMjV6TTcuMTE5IDIwLjQ1MkgzLjU1NVY5aDMuNTY0djExLjQ1MnpNMjIuMjI1IDBIMS43NzFDLjc5MiAwIDAgLjc3NCAwIDEuNzI5djIwLjU0MkMwIDIzLjIyNy43OTIgMjQgMS43NzEgMjRoMjAuNDUxQzIzLjIgMjQgMjQgMjMuMjI3IDI0IDIyLjI3MVYxLjcyOUMyNCAuNzc0IDIzLjIgMCAyMi4yMjIgMGguMDAzeiIvPjwvc3ZnPg==" alt="LinkedIn: messingfeld"></a></p>

## Auf einen Blick

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/c2cf25348018600909ea3bcde6540561938665db/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: gestörte Aufzüge, gestörte Fahrtreppen, Verfügbarkeit der Aufzüge und die längste laufende Aufzugstörung">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Aufzüge gestört | 5 von 65 |
| Aufzüge verfügbar, Ø der letzten 30 Tage | 97,2 % |
| Beendete Störungen an Aufzügen seit Beginn | 32 |
| … typische Dauer (Median) | 8 Std. |
| Fahrtreppen gestört | 45 von 264 |
| Fahrtreppen verfügbar, Ø der letzten 30 Tage | 82,1 % |
| Beendete Störungen an Fahrtreppen seit Beginn | 259 |
| … typische Dauer (Median) | 4 Std. |
| Haltestellen mit Aufzug oder Fahrtreppe | 42 |
| Abrufe seit Beginn (17. Dezember 2026) | 1.548 |
| … davon brauchbar | 1.388 |
<!-- /generated:kennzahlen -->

</details>

## Was ist gerade gestört?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/c2cf25348018600909ea3bcde6540561938665db/docs/images/karte.svg" width="800"
       alt="Karte von Köln mit nummerierten Haltestellen, an denen Aufzüge oder Fahrtreppen gestört sind, daneben je Haltestelle die Zahl der gestörten Anlagen">
</p>

### Aufzüge

<!-- generated:aufzug-gestoert -->
| Haltestelle | Aufzug | gestört seit | Dauer bisher |
| :--- | :--- | :--- | ---: |
| Dom/Hbf | `011-04` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Mülheim Wiener Platz | `060-01` | Fr 1.1., 15:22 Uhr | 18 Std. |
| Bensberg | `100-01` | Fr 1.1., 18:37 Uhr | 14 Std. |
| Heumarkt | `014-01` | Sa 2.1., 03:22 Uhr | 6 Std. |
| Appellhofplatz | `021-01` | Sa 2.1., 09:07 Uhr | 0 Min. |
<!-- /generated:aufzug-gestoert -->

### Fahrtreppen

<details>
<summary>Alle gestörten Fahrtreppen als Tabelle</summary>

<!-- generated:fahrtreppe-gestoert -->
| Haltestelle | Fahrtreppe | gestört seit | Dauer bisher |
| :--- | :--- | :--- | ---: |
| Amsterdamer Str./Gürtel | `051-52` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Bensberg | `100-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Bf Deutz/Messe | `083-56` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Bf Deutz/Messe | `083-57` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Breslauer Platz/Hbf | `012-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Breslauer Platz/Hbf | `012-62` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Chlodwigplatz | `018-55` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Christophstr./Mediapark | `143-53` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Christophstr./Mediapark | `143-54` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Dom/Hbf | `011-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Dom/Hbf | `011-57` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Escher Str. | `054-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Friesenplatz | `142-56` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Hans-Böckler-Platz/Bf West | `159-52` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Hansaring | `001-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Hansaring | `001-52` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Heumarkt | `081-52` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Kalk Kapelle | `092-53` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Kalk Post | `091-52` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Mülheim Wiener Platz | `060-53` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Neumarkt | `034-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Poststr. | `033-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Rudolfplatz | `141-51` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Rudolfplatz | `141-53` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Severinstr. | `016-53` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Severinstr. | `016-62` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Venloer Str./Gürtel | `156-54` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Vingst | `093-52` | vor Do 17.12., 22:20 Uhr | mindestens 15 Tage |
| Bf Deutz/Messe | `083-61` | Mo 21.12., 14:37 Uhr | 12 Tage |
| Bf Deutz/Messe | `083-62` | Mo 21.12., 15:07 Uhr | 12 Tage |
| Appellhofplatz | `021-58` | Mi 23.12., 16:22 Uhr | 10 Tage |
| Bf Mülheim | `061-52` | Do 24.12., 12:52 Uhr | 9 Tage |
| Piusstr. | `158-51` | Sa 26.12., 13:07 Uhr | 7 Tage |
| Fuldaer Str. | `095-52` | Mo 28.12., 17:52 Uhr | 5 Tage |
| Rudolfplatz | `141-58` | Do 31.12., 16:52 Uhr | 40 Std. |
| Neumarkt | `034-58` | Fr 1.1., 10:37 Uhr | 22 Std. |
| Bonner Wall | `019-53` | Fr 1.1., 17:37 Uhr | 16 Std. |
| Friesenplatz | `142-55` | Fr 1.1., 21:37 Uhr | 12 Std. |
| Bf Deutz/Messe | `083-55` | Fr 1.1., 23:37 Uhr | 10 Std. |
| Hansaring | `001-54` | Fr 1.1., 23:37 Uhr | 10 Std. |
| Venloer Str./Gürtel | `156-51` | Fr 1.1., 23:37 Uhr | 10 Std. |
| Venloer Str./Gürtel | `156-58` | Fr 1.1., 23:37 Uhr | 10 Std. |
| Bensberg | `100-52` | Sa 2.1., 03:22 Uhr | 6 Std. |
| Körnerstr. | `157-52` | Sa 2.1., 06:07 Uhr | 3 Std. |
| Neumarkt | `034-61` | Sa 2.1., 07:37 Uhr | 2 Std. |
<!-- /generated:fahrtreppe-gestoert -->

</details>

## Wie lange dauert es?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/c2cf25348018600909ea3bcde6540561938665db/docs/images/dauer.svg" width="800"
       alt="Balkendiagramm der längsten laufenden Störungen an Aufzügen und Fahrtreppen, dazu die typische Dauer beendeter Störungen">
</p>

„Mindestens“ und „≥“ heißen: Die Anlage war schon beim ersten Abruf gestört. Der wahre Beginn ist unbekannt.

<details>
<summary>Die 20 zuletzt beendeten Störungen</summary>

<!-- generated:beendet -->
| Anlage | Haltestelle | Kennung | wieder in Betrieb | Dauer |
| :--- | :--- | :--- | :--- | ---: |
| Aufzug | Venloer Str./Gürtel | `156-01` | Sa 2.1., 00:22 Uhr | 1 Std. |
| Fahrtreppe | Venloer Str./Gürtel | `156-58` | Fr 1.1., 21:22 Uhr | 45 Min. |
| Fahrtreppe | Dom/Hbf | `011-53` | Fr 1.1., 20:37 Uhr | 1 Std. |
| Fahrtreppe | Hans-Böckler-Platz/Bf West | `159-51` | Fr 1.1., 20:37 Uhr | 3 Std. |
| Fahrtreppe | Heumarkt | `081-53` | Fr 1.1., 20:37 Uhr | 1 Std. |
| Fahrtreppe | Venloer Str./Gürtel | `156-51` | Fr 1.1., 19:37 Uhr | 2 Std. |
| Fahrtreppe | Venloer Str./Gürtel | `156-58` | Fr 1.1., 15:22 Uhr | 5 Std. |
| Fahrtreppe | Breslauer Platz/Hbf | `012-52` | Fr 1.1., 14:52 Uhr | 4 Std. |
| Fahrtreppe | Kalk Kapelle | `092-52` | Fr 1.1., 14:52 Uhr | 11 Std. |
| Fahrtreppe | Rudolfplatz | `141-55` | Fr 1.1., 14:52 Uhr | 4 Std. |
| Fahrtreppe | Appellhofplatz | `021-57` | Fr 1.1., 12:37 Uhr | 10 Std. |
| Fahrtreppe | Kalk Post | `091-55` | Fr 1.1., 12:37 Uhr | 10 Std. |
| Fahrtreppe | Ebertplatz | `002-62` | Fr 1.1., 10:37 Uhr | 8 Std. |
| Fahrtreppe | Friesenplatz | `142-65` | Fr 1.1., 10:37 Uhr | 7 Std. |
| Fahrtreppe | Hansaring | `001-54` | Fr 1.1., 10:37 Uhr | 8 Std. |
| Aufzug | Dom/Hbf | `011-03` | Fr 1.1., 08:52 Uhr | 6 Std. |
| Fahrtreppe | Venloer Str./Gürtel | `156-51` | Fr 1.1., 03:37 Uhr | 1 Std. |
| Fahrtreppe | Neusser Str./Gürtel | `007-55` | Fr 1.1., 02:37 Uhr | 8 Std. |
| Fahrtreppe | Severinstr. | `016-51` | Fr 1.1., 02:37 Uhr | 7 Std. |
| Fahrtreppe | Appellhofplatz | `021-55` | Do 31.12., 18:07 Uhr | 2 Std. |
<!-- /generated:beendet -->

</details>

## Wie zuverlässig sind die Haltestellen?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/c2cf25348018600909ea3bcde6540561938665db/docs/images/verfuegbarkeit.svg" width="800"
       alt="Balkendiagramm der Haltestellen mit der niedrigsten Verfügbarkeit, getrennt nach Aufzügen und Fahrtreppen">
</p>

Verfügbarkeit ist der Anteil der beobachteten Zeit ohne gemeldete Störung, sortiert nach allen Anlagen einer Haltestelle
zusammen. Den Grund einer Störung nennt der Feed nicht:
Auch eine geplante Wartung oder Sanierung kann darin stecken.

<details>
<summary>Alle Haltestellen als Tabelle</summary>

<!-- generated:verfuegbarkeit -->
| Haltestelle | Aufzüge | verfügbar | Fahrtreppen | verfügbar |
| :--- | ---: | ---: | ---: | ---: |
| Escher Str. | – | – | 2 | 48,7 % |
| Bensberg | 1 | 91,4 % | 2 | 46,1 % |
| Fuldaer Str. | – | – | 2 | 63,7 % |
| Christophstr./Mediapark | 2 | 96,5 % | 4 | 47,3 % |
| Hansaring | 2 | 100,0 % | 4 | 47,6 % |
| Poststr. | 2 | 100,0 % | 1 | 0,0 % |
| Bf Deutz/Messe | 3 | 98,1 % | 14 | 63,6 % |
| Dom/Hbf | 4 | 74,6 % | 8 | 71,0 % |
| Breslauer Platz/Hbf | 2 | 96,3 % | 12 | 70,5 % |
| Rudolfplatz | 2 | 100,0 % | 10 | 69,4 % |
| Amsterdamer Str./Gürtel | 2 | 100,0 % | 2 | 49,8 % |
| Vingst | 2 | 100,0 % | 2 | 50,0 % |
| Kalk Post | 2 | 100,0 % | 5 | 67,3 % |
| Severinstr. | 4 | 100,0 % | 7 | 67,0 % |
| Mülheim Wiener Platz | 2 | 97,6 % | 7 | 75,6 % |
| Piusstr. | 1 | 100,0 % | 4 | 76,9 % |
| Appellhofplatz | 2 | 100,0 % | 8 | 76,9 % |
| Hans-Böckler-Platz/Bf West | 2 | 94,1 % | 7 | 78,2 % |
| Chlodwigplatz | 1 | 96,5 % | 11 | 80,4 % |
| Kalk Kapelle | 2 | 99,8 % | 6 | 77,3 % |
| Venloer Str./Gürtel | 1 | 99,7 % | 10 | 85,0 % |
| Lohsestr. | – | – | 6 | 88,0 % |
| Friesenplatz | – | – | 24 | 90,0 % |
| Bf Mülheim | 2 | 100,0 % | 4 | 85,7 % |
| Neumarkt | 4 | 99,2 % | 10 | 88,4 % |
| Florastr. | 2 | 99,9 % | 8 | 92,0 % |
| Heumarkt | 2 | 99,2 % | 19 | 93,7 % |
| Neusser Str./Gürtel | 2 | 93,3 % | 6 | 95,4 % |
| Ebertplatz | 2 | 100,0 % | 8 | 94,0 % |
| Kartäuserhof | 1 | 93,0 % | 6 | 96,1 % |
| Rochusplatz | 1 | 100,0 % | 7 | 96,8 % |
| Geldernstr./Parkgürtel | – | – | 4 | 97,8 % |
| Rathaus | 1 | 100,0 % | 5 | 98,1 % |
| Körnerstr. | 1 | 97,6 % | 4 | 98,7 % |
| Deutz Technische Hochschule | – | – | 4 | 98,4 % |
| Bonner Wall | 2 | 100,0 % | 8 | 98,9 % |
| Akazienweg | 1 | 100,0 % | 4 | 99,1 % |
| Boltensternstr. | 2 | 99,5 % | – | – |
| Chorweiler | – | – | 1 | 99,6 % |
| Leyendeckerstr. | 1 | 100,0 % | 6 | 100,0 % |
| Heimersdorf | 2 | 100,0 % | – | – |
| Reichenspergerplatz | – | – | 2 | 100,0 % |
<!-- /generated:verfuegbarkeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/c2cf25348018600909ea3bcde6540561938665db/docs/images/verlauf.svg" width="800"
       alt="Zwei Balkendiagramme: mittlerer Anteil gestörter Aufzüge und gestörter Fahrtreppen je Tag">
</p>

<details>
<summary>Die letzten 14 Tage als Tabelle</summary>

<!-- generated:verlauf -->
| Tag | Aufzüge gestört | Fahrtreppen gestört | Abrufe |
| :--- | ---: | ---: | ---: |
| Sa 2.1. | 5,6 % | 16,3 % | 35 |
| Fr 1.1. | 2,9 % | 14,9 % | 92 |
| Do 31.12. | 2,5 % | 14,3 % | 95 |
| Mi 30.12. | 4,2 % | 15,3 % | 92 |
| Di 29.12. | 3,6 % | 15,1 % | 91 |
| Mo 28.12. | 2,8 % | 15,6 % | 88 |
| So 27.12. | 1,8 % | 15,9 % | 93 |
| Sa 26.12. | 1,6 % | 15,4 % | 86 |
| Fr 25.12. | 1,6 % | 15,7 % | 86 |
| Do 24.12. | 1,5 % | 16,6 % | 93 |
| Mi 23.12. | 3,4 % | 19,0 % | 85 |
| Di 22.12. | 4,4 % | 18,2 % | 90 |
| Mo 21.12. | 3,5 % | 22,5 % | 88 |
| So 20.12. | 2,4 % | 23,4 % | 85 |
<!-- /generated:verlauf -->

</details>

## So wird gerechnet

* Der Feed nennt nur, was gerade gestört ist, nicht seit wann. **Beginn** ist der erste Abruf mit der Störung, **Ende** der
  erste Abruf ohne sie. Beide Zeiten sind so genau wie der Abstand zweier Abrufe.
* Ist ein Feed nicht erreichbar, eingefroren oder plötzlich leer, **zählt der Abruf nicht**. Ein Ausfall des Feeds sieht
  sonst aus wie eine Reparatur.
* Lücken von mehr als drei Stunden zwischen zwei Abrufen zählen nicht als beobachtete Zeit.
* Tage zählen in **Berliner Zeit**.

Mehr dazu in [docs/methodik.md](docs/methodik.md), die Datenablage steht in [docs/daten.md](docs/daten.md).

## Selbst ausführen

Voraussetzung ist [uv](https://docs.astral.sh/uv/).

```sh
make setup     # Abhängigkeiten installieren (uv sync)
make collect   # einen Abruf machen und die Historie fortschreiben
make report    # Statistiken, Grafiken und diese README neu erzeugen
make update    # beides (wie die Pipeline)
make watch     # alle 15 Minuten abrufen, bis Strg+C
make health    # prüfen, ob beide Feeds brauchbare Daten liefern
make test      # Tests
make geo       # Stadtteil-Grenzen neu vom Geoportal Köln laden
```

## Automatisierung

[`.github/workflows/collect.yml`](.github/workflows/collect.yml) läuft alle 15 Minuten: Feeds abrufen, Historie
fortschreiben, Grafiken und README neu erzeugen, committen. Den Takt gibt eine Azure Logic App vor, die den Workflow über
die GitHub-API startet; GitHubs eigener Zeitplan bleibt als Reserve eingetragen. Über
*Actions → Update Aufzug data → Run workflow* geht es auch von Hand. Ein Teil der Runner von GitHub
erreicht den Server der KVB nicht. Solche Läufe zählen nicht, der nächste klappt meist wieder. Erst nach zwei Stunden
ohne brauchbare Daten schlägt der Lauf fehl.

## Mitmachen

Fehler gefunden oder eine Idee? Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Hilfe steht in [SUPPORT.md](SUPPORT.md),
Änderungen im [CHANGELOG.md](CHANGELOG.md).

## Quellen und Lizenz

* **Störungen und Anlagen:** [Open-Data-Angebot der KVB](https://www.kvb.koeln/service/open_data.html). Die KVB nennt dafür
  keine Lizenz. Dieses Projekt veröffentlicht daraus abgeleitete Störungszeiten und Statistiken, nicht die Feeds selbst.
* **Stadtteile:** [Geoportal der Stadt Köln](https://geoportal.stadt-koeln.de/), Dienst *Basiskarten/kgg*, Ebene *Stadtteil*.
* **Code:** MIT-Lizenz, siehe [LICENSE](LICENSE).

Dieses Projekt ist privat und steht in keiner Verbindung zur KVB oder zur Stadt Köln.
