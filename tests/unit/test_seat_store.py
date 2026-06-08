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


def test_list_seats_filters_available_and_reserved():
    store = SeatStore([1, 2, 3])
    store.reserve(2, "Mina")

    assert list(store.list_seats("available")) == [(1, None), (3, None)]
    assert list(store.list_seats("reserved")) == [(2, "Mina")]


def test_list_seats_raises_for_invalid_filter():
    store = SeatStore([1, 2])

    with pytest.raises(ValueError, match="Status filter must be 'available' or 'reserved'."):
        list(store.list_seats("busy"))