from seat_reservation_system.seat_store import SeatStore


def test_reserve_and_cancel_flow() -> None:
    store = SeatStore([1, 2])
    reserved_seat_id, reserved_name = store.reserve(1, "Alex")
    assert (reserved_seat_id, reserved_name) == (1, "Alex")

    status_seat_id, status_name = store.status(1)
    assert (status_seat_id, status_name) == (1, "Alex")

    canceled_seat_id, canceled_name = store.cancel(1, "Alex")
    assert (canceled_seat_id, canceled_name) == (1, None)


def test_stats_counts_reserved_and_available() -> None:
    store = SeatStore([1, 2, 3])
    store.reserve(2, "Mina")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}


def test_move_reservation_to_available_seat() -> None:
    store = SeatStore([1, 2, 3])
    store.reserve(1, "Alex")

    seat_id, name = store.move_reservation(1, 3)

    assert (seat_id, name) == (3, "Alex")
    assert store.status(1) == (1, None)
    assert store.status(3) == (3, "Alex")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}


def test_move_reservation_checks_name_when_provided() -> None:
    store = SeatStore([1, 2])
    store.reserve(1, "Mina")

    try:
        store.move_reservation(1, 2, "Alex")
    except ValueError as exc:
        assert "Name does not match" in str(exc)
    else:
        raise AssertionError("Expected ValueError for mismatched reservation name")


def test_move_reservation_rejects_reserved_destination() -> None:
    store = SeatStore([1, 2])
    store.reserve(1, "Mina")
    store.reserve(2, "Alex")

    try:
        store.move_reservation(1, 2)
    except ValueError as exc:
        assert "Destination seat is already reserved" in str(exc)
    else:
        raise AssertionError("Expected ValueError for reserved destination seat")
