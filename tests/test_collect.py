from datetime import datetime, timedelta, timezone

import pytest

from kvb_aufzug import collect, feed, store
from conftest import DOWN, MIN15, T0, dump, feeds


def broken(typ="aufzug"):
    u = store.load_units()
    return set(u[(u["typ"] == typ) & (u["status"] == "defekt")]["id"])


def test_records_only_changes(project):
    collect.run(T0, feeds(T0, ["A1"]))
    collect.run(T0 + MIN15, feeds(T0 + MIN15, ["A1"]))
    collect.run(T0 + 2 * MIN15, feeds(T0 + 2 * MIN15, ["A2"]))
    log = store.read_log("wechsel")
    assert log[["vorher", "id", "status"]].values.tolist() == [
        ["", "A1", "defekt"], ["2026-12-17T19:15Z", "A2", "defekt"], ["2026-12-17T19:15Z", "A1", "ok"]]
    assert broken() == {"A2"}
    assert len(store.read_log("snapshots")) == 6


def test_same_minute_is_rejected(project):
    collect.run(T0, feeds(T0))
    with pytest.raises(RuntimeError):
        collect.run(T0, feeds(T0))


@pytest.mark.parametrize("status,bad", [
    ("fehler", {"aufzugsstoerung": DOWN}),
    ("fehler", {"aufzugsstoerung": b"<html>"}),
    ("veraltet", {"lifts": ["A2"], "stamp": T0 - timedelta(days=1)}),
])
def test_bad_feed_is_not_a_repair(project, status, bad):
    collect.run(T0, feeds(T0, ["A1"]))
    snaps = collect.run(T0 + MIN15, feeds(T0 + MIN15, **bad))
    assert snaps[0]["status"] == status and snaps[0]["gestoert"] == 1
    assert snaps[1]["status"] == "ok"  # der andere Feed zählt weiter
    assert broken() == {"A1"}
    assert collect.health() is None  # ein einzelner Ausfall ist noch kein Alarm
    t2 = T0 + 2 * MIN15
    collect.run(t2, feeds(t2))
    assert store.read_log("wechsel").iloc[-1]["vorher"] == "2026-12-17T19:00Z"  # letzter brauchbarer Abruf


def test_sudden_zero_is_implausible(project):
    many = [f"F{i:02d}" for i in range(1, 13)]
    collect.run(T0, feeds(T0, stairs=many))
    assert collect.run(T0 + MIN15, feeds(T0 + MIN15))[1]["status"] == "unplausibel"
    assert len(broken("fahrtreppe")) == 12


def test_inventory(project):
    with pytest.raises(feed.FeedError):
        collect.run(T0, feeds(T0, aufzuege=DOWN))  # ohne Bestand geht nichts
    collect.run(T0, feeds(T0))
    u = store.load_units()
    assert u[u["id"] == "A3"]["haltestelle"].tolist() == ["Köln Süd"]
    t1 = T0 + timedelta(days=1)
    collect.run(t1, feeds(t1, aufzuege=DOWN))  # Ausfall des Bestands stoppt den Abruf nicht
    t2 = T0 + timedelta(days=2)
    from conftest import unit
    snaps = collect.run(t2, feeds(t2, aufzuege=dump([unit("A1")])))
    assert snaps[0]["anlagen"] == 1
    assert set(store.load_units().query("typ == 'aufzug'")["id"]) == {"A1", "A2", "A3", "A4"}


def test_outage_missing_in_inventory(project):
    snap = collect.run(T0, feeds(T0, ["A9"]))[0]
    assert (snap["anlagen"], snap["gestoert"]) == (5, 1)
    assert store.load_units().set_index("id").loc["A9", "haltestelle"] == "Neumarkt"


def test_month_rollover_compresses(project):
    a = datetime(2026, 11, 30, 22, 0, tzinfo=timezone.utc)
    b = a + timedelta(minutes=70)  # in Berlin schon Dezember
    collect.run(a, feeds(a, ["A1"]))
    collect.run(b, feeds(b))
    assert sorted(p.name for p in (project / "data" / "wechsel").iterdir()) == ["2026-11.csv.gz", "2026-12.csv"]
    assert store.read_log("wechsel")["status"].tolist() == ["defekt", "ok"]


def test_health_alerts_only_after_a_while(project):
    assert collect.health()  # noch kein Abruf
    collect.run(T0, feeds(T0))
    for h, alarm in ((1, False), (2, False), (3, True)):
        t = T0 + timedelta(hours=h)
        collect.run(t, feeds(t, aufzugsstoerung=DOWN))
        assert bool(collect.health()) == alarm
    assert "Aufzüge: seit 17.12.2026, 20:00 Uhr" in collect.health()
    assert "Fahrtreppen" not in collect.health()
