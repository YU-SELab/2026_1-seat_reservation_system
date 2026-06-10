import pytest

from seat_reservation_system.seat_store import SeatStore


def test_reserve_many_reserves_all_seats():
    store = SeatStore([1, 2, 3])
    results = store.reserve_many([1, 3], "Alex")
    assert results == [(1, "Alex"), (3, "Alex")]
    assert store.status(1) == (1, "Alex")
    assert store.status(3) == (3, "Alex")
    assert store.status(2) == (2, None)


def test_reserve_many_does_not_partially_reserve_on_conflict():
    store = SeatStore([1, 2, 3])
    store.reserve(2, "Mina")
    with pytest.raises(ValueError, match="already reserved"):
        store.reserve_many([1, 2, 3], "Alex")
    # 충돌이 났으면 1, 3 도 예약되면 안 됨 (부분 예약 방지)
    assert store.status(1) == (1, None)
    assert store.status(3) == (3, None)
    assert store.status(2) == (2, "Mina")


def test_reserve_many_rejects_unknown_seat_without_side_effects():
    store = SeatStore([1, 2])
    with pytest.raises(ValueError, match="does not exist"):
        store.reserve_many([1, 99], "Alex")
    assert store.status(1) == (1, None)


def test_reserve_many_deduplicates_seat_ids():
    store = SeatStore([1, 2])
    results = store.reserve_many([1, 1, 1], "Alex")
    assert results == [(1, "Alex")]


def test_reserve_many_rejects_empty_name():
    store = SeatStore([1, 2])
    with pytest.raises(ValueError):
        store.reserve_many([1], "   ")
    assert store.status(1) == (1, None)


def test_reserve_many_strips_and_normalizes_name():
    store = SeatStore([1])
    results = store.reserve_many([1], "  Alex   Kim ")
    assert results == [(1, "Alex Kim")]


def test_reserve_many_rejects_empty_seat_list():
    store = SeatStore([1, 2])
    with pytest.raises(ValueError):
        store.reserve_many([], "Alex")
