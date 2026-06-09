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


def test_same_seat_different_dates():
    store = SeatStore([1])
    store.reserve(1, "Alex", "2026-07-01")
    store.reserve(1, "Mina", "2026-07-02")
    assert store.status(1, "2026-07-01") == (1, "Alex")
    assert store.status(1, "2026-07-02") == (1, "Mina")


def test_same_seat_same_date_raises():
    store = SeatStore([1])
    store.reserve(1, "Alex", "2026-07-01")
    with pytest.raises(ValueError, match="already reserved"):
        store.reserve(1, "Mina", "2026-07-01")


def test_list_seats_with_date():
    store = SeatStore([1, 2])
    store.reserve(1, "Alex", "2026-07-01")
    seats = dict(store.list_seats("2026-07-01"))
    assert seats[1] == "Alex"
    assert seats[2] is None


def test_stats_with_date():
    store = SeatStore([1, 2, 3])
    store.reserve(1, "Alex", "2026-07-01")
    store.reserve(2, "Mina", "2026-07-02")
    assert store.stats("2026-07-01") == {"total": 3, "reserved": 1, "available": 2}
    assert store.stats("2026-07-02") == {"total": 3, "reserved": 1, "available": 2}
    assert store.stats("2026-07-03") == {"total": 3, "reserved": 0, "available": 3}


def test_cancel_with_date():
    store = SeatStore([1])
    store.reserve(1, "Alex", "2026-07-01")
    store.cancel(1, "Alex", "2026-07-01")
    assert store.status(1, "2026-07-01") == (1, None)


def test_cancel_on_different_date_does_not_affect_other_dates():
    store = SeatStore([1])
    store.reserve(1, "Alex", "2026-07-01")
    store.reserve(1, "Alex", "2026-07-02")
    store.cancel(1, "Alex", "2026-07-01")
    assert store.status(1, "2026-07-01") == (1, None)
    assert store.status(1, "2026-07-02") == (1, "Alex")
