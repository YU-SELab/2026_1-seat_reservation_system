from datetime import datetime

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


def test_reserved_at_tracks_and_clears_reservation_time():
    reserved_time = datetime(2026, 12, 25, 12, 25, 0)
    # 실행 시각과 관계없이 같은 예약 시간이 저장되는지 확인한다.
    store = SeatStore([1], current_time_provider=lambda: reserved_time)

    assert store.reserved_at(1) is None

    store.reserve(1, "Alex")
    assert store.reserved_at(1) == "2026-12-25 12:25:00"

    store.cancel(1, "Alex")
    assert store.reserved_at(1) is None
