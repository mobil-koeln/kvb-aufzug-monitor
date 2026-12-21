# KVB-Aufzug-Monitor · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-21.%20Dezember%202026%2C%2005%3A07%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 21. Dezember 2026, 05:07 Uhr"> <img src="https://img.shields.io/badge/Aufz%C3%BCge%20gest%C3%B6rt-3%20von%2065-333333?style=for-the-badge&labelColor=111111" alt="Aufzüge gestört: 3 von 65"> <img src="https://img.shields.io/badge/Fahrtreppen%20gest%C3%B6rt-66%20von%20264-333333?style=for-the-badge&labelColor=111111" alt="Fahrtreppen gestört: 66 von 264"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/b1f29557b98dbdbc9b713dec15b1725104a41ad0/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: gestörte Aufzüge, gestörte Fahrtreppen, Verfügbarkeit der Aufzüge und die längste laufende Aufzugstörung">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Aufzüge gestört | 3 von 65 |
| Aufzüge verfügbar, Ø der letzten 30 Tage | 97,6 % |
| Beendete Störungen an Aufzügen seit Beginn | 3 |
| … typische Dauer (Median) | 6 Std. |
| Fahrtreppen gestört | 66 von 264 |
| Fahrtreppen verfügbar, Ø der letzten 30 Tage | 76,4 % |
| Beendete Störungen an Fahrtreppen seit Beginn | 33 |
| … typische Dauer (Median) | 4 Std. |
| Haltestellen mit Aufzug oder Fahrtreppe | 42 |
| Abrufe seit Beginn (17. Dezember 2026) | 339 |
| … davon brauchbar | 292 |
<!-- /generated:kennzahlen -->

</details>

## Was ist gerade gestört?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/b1f29557b98dbdbc9b713dec15b1725104a41ad0/docs/images/karte.svg" width="800"
       alt="Karte von Köln mit nummerierten Haltestellen, an denen Aufzüge oder Fahrtreppen gestört sind, daneben je Haltestelle die Zahl der gestörten Anlagen">
</p>

### Aufzüge

<!-- generated:aufzug-gestoert -->
| Haltestelle | Aufzug | gestört seit | Dauer bisher |
| :--- | :--- | :--- | ---: |
| Dom/Hbf | `011-04` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-02` | So 20.12., 17:52 Uhr | 11 Std. |
| Christophstr./Mediapark | `143-02` | So 20.12., 18:22 Uhr | 11 Std. |
<!-- /generated:aufzug-gestoert -->

### Fahrtreppen

<details>
<summary>Alle gestörten Fahrtreppen als Tabelle</summary>

<!-- generated:fahrtreppe-gestoert -->
| Haltestelle | Fahrtreppe | gestört seit | Dauer bisher |
| :--- | :--- | :--- | ---: |
| Amsterdamer Str./Gürtel | `051-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Appellhofplatz | `021-57` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Bensberg | `100-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Bf Deutz/Messe | `083-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Bf Deutz/Messe | `083-55` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Bf Deutz/Messe | `083-56` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Bf Deutz/Messe | `083-57` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Bf Deutz/Messe | `083-58` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Bf Deutz/Messe | `083-59` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-54` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-61` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-62` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-65` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Breslauer Platz/Hbf | `012-67` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Chlodwigplatz | `018-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Chlodwigplatz | `018-55` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Chlodwigplatz | `018-57` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Christophstr./Mediapark | `143-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Christophstr./Mediapark | `143-54` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Dom/Hbf | `011-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Dom/Hbf | `011-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Dom/Hbf | `011-57` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Ebertplatz | `002-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Escher Str. | `054-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Florastr. | `006-56` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Friesenplatz | `142-56` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Friesenplatz | `142-60` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Fuldaer Str. | `095-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Hans-Böckler-Platz/Bf West | `159-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Hans-Böckler-Platz/Bf West | `159-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Hansaring | `001-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Hansaring | `001-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Heumarkt | `081-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Kalk Kapelle | `092-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Kalk Kapelle | `092-55` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Kalk Post | `091-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Kalk Post | `091-54` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Kartäuserhof | `017-62` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Lohsestr. | `005-56` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Mülheim Wiener Platz | `060-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Mülheim Wiener Platz | `060-54` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Neumarkt | `034-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Neusser Str./Gürtel | `007-55` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Piusstr. | `158-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Piusstr. | `158-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Poststr. | `033-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Rudolfplatz | `141-51` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Rudolfplatz | `141-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Rudolfplatz | `141-60` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Severinstr. | `016-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Severinstr. | `016-53` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Severinstr. | `016-62` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Venloer Str./Gürtel | `156-54` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Venloer Str./Gürtel | `156-57` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Vingst | `093-52` | vor Do 17.12., 22:20 Uhr | mindestens 3 Tage |
| Rudolfplatz | `141-58` | Fr 18.12., 02:52 Uhr | 3 Tage |
| Friesenplatz | `142-55` | Sa 19.12., 08:52 Uhr | 44 Std. |
| Florastr. | `006-54` | So 20.12., 14:07 Uhr | 15 Std. |
| Friesenplatz | `142-53` | So 20.12., 18:52 Uhr | 10 Std. |
| Friesenplatz | `142-52` | So 20.12., 23:22 Uhr | 6 Std. |
| Christophstr./Mediapark | `143-52` | So 20.12., 23:37 Uhr | 6 Std. |
| Rudolfplatz | `141-52` | Mo 21.12., 00:22 Uhr | 5 Std. |
| Christophstr./Mediapark | `143-51` | Mo 21.12., 02:22 Uhr | 3 Std. |
| Friesenplatz | `142-62` | Mo 21.12., 03:07 Uhr | 2 Std. |
<!-- /generated:fahrtreppe-gestoert -->

</details>

## Wie lange dauert es?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/b1f29557b98dbdbc9b713dec15b1725104a41ad0/docs/images/dauer.svg" width="800"
       alt="Balkendiagramm der längsten laufenden Störungen an Aufzügen und Fahrtreppen, dazu die typische Dauer beendeter Störungen">
</p>

„Mindestens“ und „≥“ heißen: Die Anlage war schon beim ersten Abruf gestört. Der wahre Beginn ist unbekannt.

<details>
<summary>Die 20 zuletzt beendeten Störungen</summary>

<!-- generated:beendet -->
| Anlage | Haltestelle | Kennung | wieder in Betrieb | Dauer |
| :--- | :--- | :--- | :--- | ---: |
| Fahrtreppe | Heumarkt | `081-54` | So 20.12., 18:37 Uhr | 30 Min. |
| Fahrtreppe | Breslauer Platz/Hbf | `012-64` | So 20.12., 18:07 Uhr | 2 Std. |
| Fahrtreppe | Friesenplatz | `142-53` | So 20.12., 18:07 Uhr | 2 Std. |
| Fahrtreppe | Hans-Böckler-Platz/Bf West | `159-54` | So 20.12., 15:37 Uhr | 2 Std. |
| Aufzug | Neumarkt | `034-02` | So 20.12., 13:52 Uhr | 2 Std. |
| Fahrtreppe | Kalk Post | `091-51` | So 20.12., 11:22 Uhr | 5 Std. |
| Fahrtreppe | Mülheim Wiener Platz | `060-52` | So 20.12., 11:22 Uhr | 3 Std. |
| Fahrtreppe | Ebertplatz | `002-62` | So 20.12., 10:22 Uhr | 7 Std. |
| Fahrtreppe | Ebertplatz | `002-59` | So 20.12., 10:22 Uhr | 4 Std. |
| Fahrtreppe | Florastr. | `006-52` | So 20.12., 10:22 Uhr | 7 Std. |
| Fahrtreppe | Rochusplatz | `154-54` | So 20.12., 10:22 Uhr | mindestens 3 Tage |
| Fahrtreppe | Bf Deutz/Messe | `083-63` | So 20.12., 09:07 Uhr | mindestens 2 Tage |
| Fahrtreppe | Friesenplatz | `142-53` | So 20.12., 00:07 Uhr | 4 Std. |
| Fahrtreppe | Ebertplatz | `002-62` | Sa 19.12., 22:22 Uhr | 4 Std. |
| Fahrtreppe | Florastr. | `006-54` | Sa 19.12., 22:22 Uhr | 4 Std. |
| Fahrtreppe | Hans-Böckler-Platz/Bf West | `159-54` | Sa 19.12., 22:22 Uhr | 4 Std. |
| Fahrtreppe | Neusser Str./Gürtel | `007-51` | Sa 19.12., 22:22 Uhr | 4 Std. |
| Fahrtreppe | Heumarkt | `014-64` | Sa 19.12., 22:07 Uhr | 4 Std. |
| Fahrtreppe | Appellhofplatz | `022-52` | Sa 19.12., 14:22 Uhr | 8 Std. |
| Fahrtreppe | Appellhofplatz | `021-55` | Sa 19.12., 14:22 Uhr | 3 Std. |
<!-- /generated:beendet -->

</details>

## Wie zuverlässig sind die Haltestellen?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/b1f29557b98dbdbc9b713dec15b1725104a41ad0/docs/images/verfuegbarkeit.svg" width="800"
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
| Breslauer Platz/Hbf | 2 | 92,9 % | 12 | 41,5 % |
| Escher Str. | – | – | 2 | 50,0 % |
| Fuldaer Str. | – | – | 2 | 50,0 % |
| Piusstr. | 1 | 100,0 % | 4 | 50,0 % |
| Bf Deutz/Messe | 3 | 100,0 % | 14 | 51,8 % |
| Christophstr./Mediapark | 2 | 93,2 % | 4 | 47,4 % |
| Rudolfplatz | 2 | 100,0 % | 10 | 58,4 % |
| Dom/Hbf | 4 | 75,0 % | 8 | 62,5 % |
| Hansaring | 2 | 100,0 % | 4 | 50,0 % |
| Bensberg | 1 | 100,0 % | 2 | 50,0 % |
| Poststr. | 2 | 100,0 % | 1 | 0,0 % |
| Kalk Post | 2 | 100,0 % | 5 | 58,7 % |
| Severinstr. | 4 | 100,0 % | 7 | 57,1 % |
| Chlodwigplatz | 1 | 100,0 % | 11 | 72,1 % |
| Kalk Kapelle | 2 | 100,0 % | 6 | 66,5 % |
| Amsterdamer Str./Gürtel | 2 | 100,0 % | 2 | 50,0 % |
| Vingst | 2 | 100,0 % | 2 | 50,0 % |
| Hans-Böckler-Platz/Bf West | 2 | 100,0 % | 7 | 70,3 % |
| Mülheim Wiener Platz | 2 | 100,0 % | 7 | 70,8 % |
| Venloer Str./Gürtel | 1 | 100,0 % | 10 | 79,5 % |
| Florastr. | 2 | 100,0 % | 8 | 79,0 % |
| Lohsestr. | – | – | 6 | 83,3 % |
| Neusser Str./Gürtel | 2 | 94,0 % | 6 | 82,5 % |
| Kartäuserhof | 1 | 100,0 % | 6 | 83,3 % |
| Ebertplatz | 2 | 100,0 % | 8 | 84,7 % |
| Friesenplatz | – | – | 24 | 88,1 % |
| Appellhofplatz | 2 | 100,0 % | 8 | 85,7 % |
| Rochusplatz | 1 | 100,0 % | 7 | 89,1 % |
| Neumarkt | 4 | 96,7 % | 10 | 90,0 % |
| Heumarkt | 2 | 100,0 % | 19 | 93,5 % |
| Körnerstr. | 1 | 100,0 % | 4 | 97,8 % |
| Akazienweg | 1 | 100,0 % | 4 | 100,0 % |
| Bf Mülheim | 2 | 100,0 % | 4 | 100,0 % |
| Boltensternstr. | 2 | 100,0 % | – | – |
| Bonner Wall | 2 | 100,0 % | 8 | 100,0 % |
| Chorweiler | – | – | 1 | 100,0 % |
| Deutz Technische Hochschule | – | – | 4 | 100,0 % |
| Geldernstr./Parkgürtel | – | – | 4 | 100,0 % |
| Heimersdorf | 2 | 100,0 % | – | – |
| Leyendeckerstr. | 1 | 100,0 % | 6 | 100,0 % |
| Rathaus | 1 | 100,0 % | 5 | 100,0 % |
| Reichenspergerplatz | – | – | 2 | 100,0 % |
<!-- /generated:verfuegbarkeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-aufzug-monitor/b1f29557b98dbdbc9b713dec15b1725104a41ad0/docs/images/verlauf.svg" width="800"
       alt="Zwei Balkendiagramme: mittlerer Anteil gestörter Aufzüge und gestörter Fahrtreppen je Tag">
</p>

<details>
<summary>Die letzten 14 Tage als Tabelle</summary>

<!-- generated:verlauf -->
| Tag | Aufzüge gestört | Fahrtreppen gestört | Abrufe |
| :--- | ---: | ---: | ---: |
| Mo 21.12. | 4,6 % | 24,6 % | 18 |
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
