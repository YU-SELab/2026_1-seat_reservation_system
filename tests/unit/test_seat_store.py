from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import ZONES, get_zone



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

def test_list_by_zone_returns_correct_seats():
    store = SeatStore(list(range(1, 21)))
    result = store.list_by_zone("A")
    seat_ids = [s[0] for s in result]
    assert seat_ids == ZONES["A"]

def test_list_by_zone_invalid_raises():
    store = SeatStore(list(range(1, 21)))
    try:
        store.list_by_zone("Z")
    except ValueError as exc:
        assert "Zone" in str(exc)
    else:
        raise AssertionError("Expected ValueError for invalid zone")


def test_get_zone_returns_correct_zone():
    assert get_zone(1) == "A"
    assert get_zone(8) == "B"
    assert get_zone(15) == "C"