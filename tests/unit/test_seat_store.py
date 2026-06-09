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


def test_find_by_name_matches_reserved_seats_case_insensitively():
    store = SeatStore([1, 2, 3, 4])
    store.reserve(1, "Alex")
    store.reserve(2, "Alexa")
    store.reserve(3, "Mina")

    assert store.find_by_name("ALEX") == [(1, "Alex"), (2, "Alexa")]


def test_find_by_name_returns_empty_list_when_no_reservation_matches():
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")

    assert store.find_by_name("Mina") == []
