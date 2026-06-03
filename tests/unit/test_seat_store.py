import pytest

from seat_reservation_system.seat_store import SeatStore


def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2])
    seat_id, name = store.reserve(1, "Alex")
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.status(1)
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.cancel(1, "Alex")
    assert (seat_id, name) == (1, None)


def test_stats_counts_reserved_and_available():
    store = SeatStore([1, 2, 3])
    store.reserve(2, "Mina")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}


def test_list_seats_filters_by_zone():
    store = SeatStore([1, 2, 3, 4], zones={1: "A", 2: "A", 3: "B", 4: "B"})
    assert [seat_id for seat_id, _ in store.list_seats("A")] == [1, 2]
    assert [seat_id for seat_id, _ in store.list_seats("B")] == [3, 4]


def test_list_seats_rejects_unknown_zone():
    store = SeatStore([1, 2], zones={1: "A", 2: "B"})
    with pytest.raises(ValueError, match="Zone does not exist."):
        store.list_seats("Z")


def test_zone_of_returns_zone_and_validates_seat():
    store = SeatStore([1, 2], zones={1: "A", 2: "B"})
    assert store.zone_of(1) == "A"
    with pytest.raises(ValueError, match="Seat does not exist."):
        store.zone_of(99)


def test_zone_stats_counts_per_zone():
    store = SeatStore([1, 2, 3, 4], zones={1: "A", 2: "A", 3: "B", 4: "B"})
    store.reserve(1, "Alex")
    store.reserve(3, "Mina")
    assert store.zone_stats() == {
        "A": {"total": 2, "reserved": 1, "available": 1},
        "B": {"total": 2, "reserved": 1, "available": 1},
    }


def test_store_without_zones_keeps_working():
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")
    assert store.zone_of(1) is None
    assert store.zone_stats() == {}
    assert list(store.list_seats()) == [(1, "Alex"), (2, None)]
