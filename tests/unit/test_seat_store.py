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


def test_change_name_checks_old_name():
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")

    seat_id, name = store.change_name(1, "Alex", "Mina")

    assert (seat_id, name) == (1, "Mina")
    assert store.status(1) == (1, "Mina")


def test_change_name_wrong_old_name_is_error():
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")

    try:
        store.change_name(1, "Bob", "Mina")
    except ValueError as exc:
        assert str(exc) == "Name does not match the reservation."
    else:
        assert False

    assert store.status(1) == (1, "Alex")
