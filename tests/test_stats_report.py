import xml.etree.ElementTree as ET

import pytest

from kvb_aufzug import charts, collect, report, stats, store
from conftest import DOWN, MIN15, T0, feeds

NAMES = {"auf-einen-blick", "karte", "dauer", "verfuegbarkeit", "verlauf"}


def play(steps):
    """steps: (Viertelstunde, gestörte Aufzüge)"""
    for k, lifts in steps:
        collect.run(T0 + k * MIN15, feeds(T0 + k * MIN15, lifts))
    return stats.outages(store.read_log("wechsel"), store.load_units())


def test_outages(project):
    out = play([(0, ["A1"]), (1, ["A1", "A2"]), (2, ["A2"]), (4, []), (5, ["A2"])])
    assert out[["id", "dauer_h", "mindestens", "offen"]].fillna(-1).values.tolist() == [
        ["A1", 0.5, True, False], ["A2", 0.75, False, False], ["A2", -1, False, True]]


def test_availability_ignores_long_gaps(project):
    # 1 h gestört, dann 24 h ohne Abruf, dann 1 h in Betrieb: 50 % der beobachteten Zeit
    out = play([*((k, ["A1"]) for k in range(5)), *((k, []) for k in range(100, 105))])
    now = T0 + 104 * MIN15
    ua = stats.unit_availability(out, store.read_log("snapshots"), store.load_units(), now).set_index("id")
    assert ua.loc["A1", "beobachtet"] == pytest.approx(2)
    assert ua.loc["A1", "gestoert_h"] == pytest.approx(1)
    assert ua.loc["A2", "gestoert_h"] == 0
    st = stats.station_availability(ua.reset_index()).set_index("haltestelle")
    assert st.loc["Neumarkt", "aufzug_verf"] == pytest.approx(0.75)  # A1 und A2
    assert st.loc["Köln Süd", "aufzug_verf"] == 1
    assert st.loc["Köln Süd"].isna()["fahrtreppe_verf"]


def test_outage_share_is_weighted_by_time(project):
    play([(0, ["A1"]), (3, []), (4, [])])  # 45 Min. mit 1 von 4, 15 Min. mit 0
    assert stats.outage_share(store.read_log("snapshots"), "aufzug", T0) == pytest.approx(0.25 * 0.75)


@pytest.mark.parametrize("h,m,text", [(0.75, False, "45 Min."), (31, False, "31 Std."), (31, True, "≥ 31 Std."),
                                      (24 * 12, False, "12 Tage"), (float("nan"), False, "–")])
def test_dauer(h, m, text):
    assert charts.dauer(h, m) == text


def svgs(project):
    files = list((project / "docs" / "images").glob("*.svg"))
    for f in files:
        ET.parse(f)
        assert "nan" not in f.read_text().lower().replace("finanz", "")
    return {f.stem for f in files}


def test_report_without_data(project):
    report.build(now=T0)
    assert svgs(project) == NAMES


def test_report_with_data(project):
    play([(0, ["A1"]), (1, ["A1", "A3"]), (2, ["A3"])])
    report.build()
    assert svgs(project) == NAMES
    text = (project / "README.md").read_text()
    assert "| Köln Süd | `A3` | Do 17.12., 20:15 Uhr | 15 Min. |" in text
    assert "| Aufzug | Neumarkt | `A1` | Do 17.12., 20:30 Uhr | mindestens 30 Min. |" in text
    assert "Auswertung ab 24 Stunden" in text
    csv = (project / "data" / "stoerungen.csv").read_text().splitlines()
    assert csv[1] == "aufzug,A1,Neumarkt,2026-12-17T19:00Z,,2026-12-17T19:30Z,2026-12-17T19:15Z,0.5"


def test_report_after_more_than_a_day(project):
    play([(k * 8, ["A1"] if k < 6 else []) for k in range(20)])
    report.build()
    text = (project / "README.md").read_text()
    assert "Auswertung ab" not in text and "| Neumarkt | 2 |" in text
    assert svgs(project) == NAMES


def test_report_warns_about_bad_feed(project):
    collect.run(T0, feeds(T0, ["A1"], aufzugsstoerung=DOWN))
    report.build()
    assert "[!WARNING]" in (project / "README.md").read_text()  # noch nie ein brauchbarer Abruf


def test_stand_is_last_good_poll(project):
    play([(0, ["A1"])])
    t = T0 + MIN15
    collect.run(t, feeds(t, aufzugsstoerung=DOWN, fahrtreppenstoerung=DOWN))
    report.build()
    text = (project / "README.md").read_text()
    assert "Stand: 17. Dezember 2026, 20:00 Uhr" in text and "[!WARNING]" not in text


def test_pin_images(project):
    sha = "a" * 40
    once = report.pin_images('<img src="docs/images/karte.svg">', sha)
    assert once == f'<img src="{report.RAW}{sha}/docs/images/karte.svg">'
    assert report.pin_images(once, "b" * 40).count("b" * 40) == 1
    with pytest.raises(ValueError):
        report.pin_images(once, "main")


def test_readme_shows_every_image(project):
    text = (project / "README.md").read_text()
    assert all(f"docs/images/{n}.svg" in text for n in NAMES)


def test_map_covers_every_station_except_bensberg():
    """Schlägt an, wenn eine neue Haltestelle neben dem Kartenausschnitt liegt."""
    import pandas as pd
    from conftest import REPO

    u = pd.read_csv(REPO / "data" / "current" / "anlagen.csv")
    a, b, c, d = charts.MAP_BOUNDS
    outside = u[~(u["lng"].between(a, c) & u["lat"].between(b, d))]
    assert set(outside["haltestelle"]) <= {"Bensberg"}
