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
    stats = store.stats()
    assert {
        key: stats[key]
        for key in (
            "total",
            "reserved",
            "available",
            "reserved_seats",
            "available_seats",
        )
    } == {
        "total": 3,
        "reserved": 1,
        "available": 2,
        "reserved_seats": [2],
        "available_seats": [1, 3],
    }
    assert stats["reservation_rate"] == pytest.approx(100 / 3)


def test_stats_handles_empty_store():
    store = SeatStore([])
    assert store.stats() == {
        "total": 0,
        "reserved": 0,
        "available": 0,
        "reservation_rate": 0.0,
        "reserved_seats": [],
        "available_seats": [],
    }
