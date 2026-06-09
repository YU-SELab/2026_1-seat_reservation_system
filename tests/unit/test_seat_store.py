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
    stats = store.stats()

    assert stats["total"] == 3
    assert stats["reserved"] == 1
    assert stats["available"] == 2
    assert stats["by_grade"] == {
        "VIP": {"total": 2, "reserved": 1, "available": 1},
        "Regular": {"total": 1, "reserved": 0, "available": 1},
    }


def test_seat_grade_and_price():
    store = SeatStore([1, 6])

    assert store.seat_grade(1) == "VIP"
    assert store.seat_price(1) == 200

    assert store.seat_grade(6) == "Regular"
    assert store.seat_price(6) == 100
