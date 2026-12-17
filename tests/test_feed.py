from datetime import timedelta

import pytest

from kvb_aufzug import feed
from conftest import T0, dump, unit


@pytest.mark.parametrize("encoding", ["utf-8", "latin-1"])
def test_both_encodings(encoding):
    out = feed.parse_outages(dump([unit("002-52", "35", "Höhe/Süd", T0)], encoding))
    assert out.units["kurz"].tolist() == ["Höhe/Süd"]
    assert out.feed_time == T0  # Ortszeit im Feed richtig umgerechnet


def test_no_outages_is_valid_and_not_stale():
    out = feed.parse_outages(dump([]))
    assert out.units.empty and not out.stale(T0)


def test_stale():
    out = feed.parse_outages(dump([unit("1", stamp=T0)]))
    assert not out.stale(T0 + timedelta(minutes=30))
    assert out.stale(T0 + timedelta(hours=3))


@pytest.mark.parametrize("raw", [b"<html>", b"{}", b"[]", b'{"features": null}', b'{"features": [{"properties": {}}]}'])
def test_garbage_raises_feed_error(raw):
    with pytest.raises(feed.FeedError):
        feed.parse_outages(raw)


def test_empty_inventory_is_an_error():
    with pytest.raises(feed.FeedError):
        feed.parse_inventory(dump([]))
