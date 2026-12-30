# KVB-Aufzug-Monitor · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-30.%20Dezember%202026%2C%2001%3A37%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 30. Dezember 2026, 01:37 Uhr"> <img src="https://img.shields.io/badge/Aufz%C3%BCge%20gest%C3%B6rt-5%20von%2065-333333?style=for-the-badge&labelColor=111111" alt="Aufzüge gestört: 5 von 65"> <img src="https://img.shields.io/badge/Fahrtreppen%20gest%C3%B6rt-41%20von%20264-333333?style=for-the-badge&labelColor=111111" alt="Fahrtreppen gestört: 41 von 264"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/6f9fe1d6a9d1add9b9d84da6eb6231190f0e3642/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: gestörte Aufzüge, gestörte Fahrtreppen, Verfügbarkeit der Aufzüge und die längste laufende Aufzugstörung">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Aufzüge gestört | 5 von 65 |
| Aufzüge verfügbar, Ø der letzten 30 Tage | 97,4 % |
| Beendete Störungen an Aufzügen seit Beginn | 22 |
| … typische Dauer (Median) | 10 Std. |
| Fahrtreppen gestört | 41 von 264 |
| Fahrtreppen verfügbar, Ø der letzten 30 Tage | 81,3 % |
| Beendete Störungen an Fahrtreppen seit Beginn | 205 |
| … typische Dauer (Median) | 3 Std. |
| Haltestellen mit Aufzug oder Fahrtreppe | 42 |
| Abrufe seit Beginn (17. Dezember 2026) | 1.220 |
| … davon brauchbar | 1.081 |
<!-- /generated:kennzahlen -->

</details>

## Was ist gerade gestört?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/6f9fe1d6a9d1add9b9d84da6eb6231190f0e3642/docs/images/karte.svg" width="800"
       alt="Karte von Köln mit nummerierten Haltestellen, an denen Aufzüge oder Fahrtreppen gestört sind, daneben je Haltestelle die Zahl der gestörten Anlagen">
</p>

### Aufzüge

<!-- generated:aufzug-gestoert -->
| Haltestelle | Aufzug | gestört seit | Dauer bisher |
| :--- | :--- | :--- | ---: |
| Dom/Hbf | `011-04` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Bf Deutz/Messe | `083-01` | Di 29.12., 15:52 Uhr | 10 Std. |
| Hans-Böckler-Platz/Bf West | `159-01` | Di 29.12., 16:52 Uhr | 9 Std. |
| Chlodwigplatz | `018-01` | Di 29.12., 23:52 Uhr | 2 Std. |
| Körnerstr. | `157-01` | Mi 30.12., 01:22 Uhr | 15 Min. |
<!-- /generated:aufzug-gestoert -->

### Fahrtreppen

<details>
<summary>Alle gestörten Fahrtreppen als Tabelle</summary>

<!-- generated:fahrtreppe-gestoert -->
| Haltestelle | Fahrtreppe | gestört seit | Dauer bisher |
| :--- | :--- | :--- | ---: |
| Amsterdamer Str./Gürtel | `051-52` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Bensberg | `100-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Bf Deutz/Messe | `083-56` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Bf Deutz/Messe | `083-57` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Breslauer Platz/Hbf | `012-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Breslauer Platz/Hbf | `012-62` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Chlodwigplatz | `018-55` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Chlodwigplatz | `018-57` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Christophstr./Mediapark | `143-53` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Christophstr./Mediapark | `143-54` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Dom/Hbf | `011-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Dom/Hbf | `011-57` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Escher Str. | `054-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Friesenplatz | `142-56` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Hans-Böckler-Platz/Bf West | `159-52` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Hansaring | `001-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Hansaring | `001-52` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Heumarkt | `081-52` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Kalk Kapelle | `092-53` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Kalk Post | `091-52` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Mülheim Wiener Platz | `060-53` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Neumarkt | `034-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Poststr. | `033-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Rudolfplatz | `141-51` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Rudolfplatz | `141-53` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Severinstr. | `016-53` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Severinstr. | `016-62` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Venloer Str./Gürtel | `156-54` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Vingst | `093-52` | vor Do 17.12., 22:20 Uhr | mindestens 12 Tage |
| Bf Deutz/Messe | `083-61` | Mo 21.12., 14:37 Uhr | 8 Tage |
| Bf Deutz/Messe | `083-62` | Mo 21.12., 15:07 Uhr | 8 Tage |
| Appellhofplatz | `021-55` | Mi 23.12., 16:07 Uhr | 6 Tage |
| Appellhofplatz | `021-58` | Mi 23.12., 16:22 Uhr | 6 Tage |
| Bf Mülheim | `061-52` | Do 24.12., 12:52 Uhr | 6 Tage |
| Piusstr. | `158-51` | Sa 26.12., 13:07 Uhr | 4 Tage |
| Fuldaer Str. | `095-52` | Mo 28.12., 17:52 Uhr | 32 Std. |
| Hansaring | `001-53` | Di 29.12., 23:07 Uhr | 2 Std. |
| Mülheim Wiener Platz | `060-57` | Di 29.12., 23:07 Uhr | 2 Std. |
| Rathaus | `013-63` | Mi 30.12., 00:07 Uhr | 2 Std. |
| Rudolfplatz | `141-56` | Mi 30.12., 00:07 Uhr | 2 Std. |
| Akazienweg | `153-51` | Mi 30.12., 01:07 Uhr | 30 Min. |
<!-- /generated:fahrtreppe-gestoert -->

</details>

## Wie lange dauert es?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/6f9fe1d6a9d1add9b9d84da6eb6231190f0e3642/docs/images/dauer.svg" width="800"
       alt="Balkendiagramm der längsten laufenden Störungen an Aufzügen und Fahrtreppen, dazu die typische Dauer beendeter Störungen">
</p>

„Mindestens“ und „≥“ heißen: Die Anlage war schon beim ersten Abruf gestört. Der wahre Beginn ist unbekannt.

<details>
<summary>Die 20 zuletzt beendeten Störungen</summary>

<!-- generated:beendet -->
| Anlage | Haltestelle | Kennung | wieder in Betrieb | Dauer |
| :--- | :--- | :--- | :--- | ---: |
| Fahrtreppe | Appellhofplatz | `021-57` | Di 29.12., 22:37 Uhr | 2 Std. |
| Fahrtreppe | Breslauer Platz/Hbf | `012-65` | Di 29.12., 21:07 Uhr | 1 Std. |
| Fahrtreppe | Hans-Böckler-Platz/Bf West | `159-51` | Di 29.12., 21:07 Uhr | 4 Std. |
| Fahrtreppe | Venloer Str./Gürtel | `156-58` | Di 29.12., 21:07 Uhr | 4 Std. |
| Fahrtreppe | Appellhofplatz | `022-52` | Di 29.12., 19:52 Uhr | 3 Std. |
| Fahrtreppe | Chlodwigplatz | `018-64` | Di 29.12., 19:52 Uhr | 2 Std. |
| Fahrtreppe | Heumarkt | `014-54` | Di 29.12., 19:52 Uhr | 3 Std. |
| Fahrtreppe | Heumarkt | `081-53` | Di 29.12., 19:52 Uhr | 3 Std. |
| Fahrtreppe | Rochusplatz | `154-55` | Di 29.12., 17:07 Uhr | 2 Std. |
| Fahrtreppe | Breslauer Platz/Hbf | `012-52` | Di 29.12., 16:52 Uhr | 2 Std. |
| Aufzug | Boltensternstr. | `076-02` | Di 29.12., 13:22 Uhr | 1 Std. |
| Fahrtreppe | Breslauer Platz/Hbf | `012-65` | Di 29.12., 12:52 Uhr | 58 Min. |
| Fahrtreppe | Ebertplatz | `002-62` | Di 29.12., 11:22 Uhr | 2 Std. |
| Fahrtreppe | Friesenplatz | `142-71` | Di 29.12., 11:22 Uhr | 2 Tage |
| Fahrtreppe | Bonner Wall | `019-54` | Di 29.12., 10:45 Uhr | 1 Std. |
| Fahrtreppe | Kalk Kapelle | `092-56` | Di 29.12., 09:22 Uhr | 10 Std. |
| Fahrtreppe | Körnerstr. | `157-52` | Di 29.12., 09:22 Uhr | 10 Std. |
| Fahrtreppe | Neumarkt | `034-56` | Di 29.12., 09:22 Uhr | 8 Std. |
| Fahrtreppe | Neumarkt | `034-61` | Di 29.12., 09:22 Uhr | 8 Std. |
| Fahrtreppe | Rochusplatz | `154-54` | Di 29.12., 09:22 Uhr | 10 Std. |
<!-- /generated:beendet -->

</details>

## Wie zuverlässig sind die Haltestellen?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/6f9fe1d6a9d1add9b9d84da6eb6231190f0e3642/docs/images/verfuegbarkeit.svg" width="800"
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
| Escher Str. | – | – | 2 | 48,5 % |
| Bensberg | 1 | 94,0 % | 2 | 46,0 % |
| Christophstr./Mediapark | 2 | 95,6 % | 4 | 46,6 % |
| Hansaring | 2 | 100,0 % | 4 | 49,3 % |
| Poststr. | 2 | 100,0 % | 1 | 0,0 % |
| Fuldaer Str. | – | – | 2 | 67,4 % |
| Bf Deutz/Messe | 3 | 98,5 % | 14 | 61,7 % |
| Breslauer Platz/Hbf | 2 | 95,3 % | 12 | 67,2 % |
| Dom/Hbf | 4 | 75,0 % | 8 | 70,1 % |
| Rudolfplatz | 2 | 100,0 % | 10 | 68,7 % |
| Kalk Post | 2 | 100,0 % | 5 | 64,6 % |
| Amsterdamer Str./Gürtel | 2 | 100,0 % | 2 | 49,7 % |
| Vingst | 2 | 100,0 % | 2 | 50,0 % |
| Severinstr. | 4 | 100,0 % | 7 | 66,1 % |
| Mülheim Wiener Platz | 2 | 100,0 % | 7 | 72,9 % |
| Chlodwigplatz | 1 | 99,4 % | 11 | 78,3 % |
| Appellhofplatz | 2 | 100,0 % | 8 | 75,1 % |
| Hans-Böckler-Platz/Bf West | 2 | 96,3 % | 7 | 76,4 % |
| Piusstr. | 1 | 100,0 % | 4 | 77,4 % |
| Kalk Kapelle | 2 | 100,0 % | 6 | 76,4 % |
| Lohsestr. | – | – | 6 | 84,7 % |
| Venloer Str./Gürtel | 1 | 100,0 % | 10 | 84,6 % |
| Friesenplatz | – | – | 24 | 89,1 % |
| Neumarkt | 4 | 99,0 % | 10 | 89,0 % |
| Bf Mülheim | 2 | 100,0 % | 4 | 88,6 % |
| Florastr. | 2 | 99,9 % | 8 | 90,6 % |
| Neusser Str./Gürtel | 2 | 91,5 % | 6 | 94,5 % |
| Heumarkt | 2 | 100,0 % | 19 | 93,7 % |
| Kartäuserhof | 1 | 91,1 % | 6 | 95,0 % |
| Ebertplatz | 2 | 100,0 % | 8 | 93,7 % |
| Rochusplatz | 1 | 100,0 % | 7 | 95,9 % |
| Geldernstr./Parkgürtel | – | – | 4 | 97,8 % |
| Deutz Technische Hochschule | – | – | 4 | 98,5 % |
| Körnerstr. | 1 | 99,9 % | 4 | 98,5 % |
| Bonner Wall | 2 | 100,0 % | 8 | 99,3 % |
| Chorweiler | – | – | 1 | 99,5 % |
| Boltensternstr. | 2 | 99,5 % | – | – |
| Rathaus | 1 | 100,0 % | 5 | 99,6 % |
| Akazienweg | 1 | 100,0 % | 4 | 100,0 % |
| Heimersdorf | 2 | 100,0 % | – | – |
| Leyendeckerstr. | 1 | 100,0 % | 6 | 100,0 % |
| Reichenspergerplatz | – | – | 2 | 100,0 % |
<!-- /generated:verfuegbarkeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/6f9fe1d6a9d1add9b9d84da6eb6231190f0e3642/docs/images/verlauf.svg" width="800"
       alt="Zwei Balkendiagramme: mittlerer Anteil gestörter Aufzüge und gestörter Fahrtreppen je Tag">
</p>

<details>
<summary>Die letzten 14 Tage als Tabelle</summary>

<!-- generated:verlauf -->
| Tag | Aufzüge gestört | Fahrtreppen gestört | Abrufe |
| :--- | ---: | ---: | ---: |
| Mi 30.12. | 6,4 % | 15,3 % | 7 |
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
| Sa 19.12. | 2,1 % | 24,3 % | 88 |
| Fr 18.12. | 2,0 % | 23,0 % | 88 |
| Do 17.12. | 3,1 % | 22,3 % | 13 |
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
