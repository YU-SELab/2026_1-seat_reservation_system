from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS


def test_grade_and_price_lookup():
    store = SeatStore(SEAT_IDS)
    assert store.grade(1) == "VIP"
    assert store.price(1) == 50000
    assert store.grade(5) == "R"
    assert store.price(5) == 30000
    assert store.grade(11) == "S"
    assert store.price(11) == 20000


def test_revenue_empty_is_zero():
    store = SeatStore(SEAT_IDS)
    revenue = store.revenue()
    assert revenue["total"] == 0
    assert revenue["by_grade"] == {}


def test_revenue_sums_reserved_seats_by_grade():
    store = SeatStore(SEAT_IDS)
    store.reserve(1, "Alex")   # VIP 50000
    store.reserve(5, "Mina")   # R   30000
    store.reserve(11, "Yuna")  # S   20000

    revenue = store.revenue()
    assert revenue["total"] == 100000
    assert revenue["by_grade"] == {"VIP": 50000, "R": 30000, "S": 20000}


def test_revenue_drops_after_cancel():
    store = SeatStore(SEAT_IDS)
    store.reserve(1, "Alex")
    store.cancel(1, "Alex")
    assert store.revenue()["total"] == 0


def test_grade_for_unknown_seat_raises():
    store = SeatStore([1, 2])
    try:
        store.grade(999)
    except ValueError as exc:
        assert "does not exist" in str(exc)
    else:
        raise AssertionError("Expected ValueError for unknown seat")
