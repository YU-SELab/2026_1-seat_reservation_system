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

    seat_id, name = store.status(1)
    assert (seat_id, name) == (1, None)


def test_cancel_without_name_clears_reserved_seat():
    store = SeatStore([1])
    store.reserve(1, "Alex")

    assert store.cancel(1) == (1, None)
    assert store.status(1) == (1, None)


def test_stats_counts_reserved_and_available():
    store = SeatStore([1, 2, 3])
    store.reserve(2, "Mina")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}


def test_stats_update_after_reserve_and_cancel_flow():
    store = SeatStore([1, 2, 3])

    store.reserve(1, "Alex")
    store.reserve(2, "Mina")
    assert store.stats() == {"total": 3, "reserved": 2, "available": 1}

    store.cancel(1, "Alex")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}
    assert store.status(2) == (2, "Mina")


def test_cannot_reserve_already_reserved_seat_and_keeps_original_owner():
    store = SeatStore([1])
    store.reserve(1, "Alex")

    with pytest.raises(ValueError, match="Seat is already reserved."):
        store.reserve(1, "Mina")

    assert store.status(1) == (1, "Alex")
    assert store.stats() == {"total": 1, "reserved": 1, "available": 0}


def test_cannot_cancel_with_wrong_name_and_keeps_reservation():
    store = SeatStore([1])
    store.reserve(1, "Alex")

    with pytest.raises(ValueError, match="Name does not match the reservation."):
        store.cancel(1, "Mina")

    assert store.status(1) == (1, "Alex")
    assert store.stats() == {"total": 1, "reserved": 1, "available": 0}


def test_cannot_cancel_available_seat():
    store = SeatStore([1])

    with pytest.raises(ValueError, match="Seat is not reserved."):
        store.cancel(1)

    assert store.status(1) == (1, None)


@pytest.mark.parametrize("action", ["reserve", "cancel", "status"])
def test_unknown_seat_raises_clear_error(action):
    store = SeatStore([1])

    with pytest.raises(ValueError, match="Seat does not exist."):
        if action == "reserve":
            store.reserve(99, "Alex")
        elif action == "cancel":
            store.cancel(99, "Alex")
        else:
            store.status(99)
