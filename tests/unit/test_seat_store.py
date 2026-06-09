import pytest
from seat_reservation_system.seat_store import SeatStore


def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2, 3])
    
    # [유지] 정상적인 1차 예약 및 취소 플로우 검증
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


def test_reserve_limit_exceeded_raises_error():
    """[신규 추가] 동일 인물이 최대 제한(2개)을 초과하여 예약할 때 차단되는지 검증하는 테스트"""
    store = SeatStore([1, 2, 3, 4])
    
    # 1번째 좌석 예약 (성공)
    store.reserve(1, "Alex")
    # 2번째 좌석 예약 (성공 - 한도 도달)
    store.reserve(2, "Alex")
    
    # 3번째 좌석 예약 시도 시 사재기 방지 에러(ValueError)가 정상적으로 터지는지 검증
    with pytest.raises(ValueError, match="사재기 방지"):
        store.reserve(3, "Alex")