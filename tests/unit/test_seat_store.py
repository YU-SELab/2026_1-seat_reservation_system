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


def test_same_user_cannot_reserve_more_than_four_seats():
    store = SeatStore([1, 2, 3, 4, 5])
    store.reserve(1, "Alex")
    store.reserve(2, "Alex")
    store.reserve(3, "Alex")
    store.reserve(4, "Alex")

    try:
        store.reserve(5, "Alex")
        assert False, "Expected ValueError when exceeding reservation limit"
    except ValueError as exc:
        assert str(exc) == "1인당 최대 4석까지만 예약할 수 있습니다."


def test_user_can_reserve_again_after_canceling_a_seat():
    store = SeatStore([1, 2, 3, 4, 5])
    store.reserve(1, "Alex")
    store.reserve(2, "Alex")
    store.reserve(3, "Alex")
    store.reserve(4, "Alex")

    store.cancel(2, "Alex")
    seat_id, name = store.reserve(5, "Alex")

    assert (seat_id, name) == (5, "Alex")


def test_auto_reserve_assigns_smallest_available_seat():
    store = SeatStore([1, 2, 3])
    store.reserve(1, "Mina")

    seat_id, name = store.auto_reserve("Alex")

    assert (seat_id, name) == (2, "Alex")


def test_auto_reserve_raises_error_when_no_seats_are_available():
    store = SeatStore([1, 2])
    store.reserve(1, "Mina")
    store.reserve(2, "Alex")

    try:
        store.auto_reserve("Jisoo")
        assert False, "Expected ValueError when no seats are available"
    except ValueError as exc:
        assert str(exc) == "예약 가능한 좌석이 없습니다."


def test_auto_reserve_respects_user_reservation_limit():
    store = SeatStore([1, 2, 3, 4, 5])
    store.reserve(1, "Alex")
    store.reserve(2, "Alex")
    store.reserve(3, "Alex")
    store.reserve(4, "Alex")

    try:
        store.auto_reserve("Alex")
        assert False, "Expected ValueError when exceeding reservation limit"
    except ValueError as exc:
        assert str(exc) == "1인당 최대 4석까지만 예약할 수 있습니다."
