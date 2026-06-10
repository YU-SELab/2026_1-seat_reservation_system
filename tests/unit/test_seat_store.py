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
def test_available_seats_returns_only_unreserved_seats():
    store = SeatStore([1, 2, 3])

    store.reserve(1, "Alex")
    store.reserve(3, "Bora")

    assert store.available_seats() == [2]


def test_available_seats_returns_empty_list_when_all_seats_are_reserved():
    store = SeatStore([1, 2])

    store.reserve(1, "Alex")
    store.reserve(2, "Bora")

    assert store.available_seats() == []    