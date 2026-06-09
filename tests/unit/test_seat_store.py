from seat_reservation_system.seat_store import SeatStore
import pytest


def test_swap_exchanges_names_between_two_seats():
    store = SeatStore([1, 2, 3])
    store.reserve(1, "Alice")
    store.reserve(2, "Bob")

    result = store.swap(1, 2)

    assert result == ((1, "Bob"), (2, "Alice"))
    assert store.status(1) == (1, "Bob")
    assert store.status(2) == (2, "Alice")
    assert store.status(3) == (3, None)


def test_swap_raises_if_seat_a_not_reserved():
    store = SeatStore([1, 2])
    store.reserve(2, "Bob")

    with pytest.raises(ValueError, match="Seat 1 is not reserved."):
        store.swap(1, 2)


def test_swap_raises_if_seat_b_not_reserved():
    store = SeatStore([1, 2])
    store.reserve(1, "Alice")

    with pytest.raises(ValueError, match="Seat 2 is not reserved."):
        store.swap(1, 2)


def test_swap_raises_if_both_seats_empty():
    store = SeatStore([1, 2])

    with pytest.raises(ValueError):
        store.swap(1, 2)


def test_swap_raises_if_same_seat():
    store = SeatStore([1, 2])
    store.reserve(1, "Alice")

    with pytest.raises(ValueError, match="Cannot swap a seat with itself."):
        store.swap(1, 1)


def test_swap_raises_if_seat_does_not_exist():
    store = SeatStore([1, 2])
    store.reserve(1, "Alice")
    store.reserve(2, "Bob")

    with pytest.raises(ValueError, match="Seat does not exist."):
        store.swap(1, 99)