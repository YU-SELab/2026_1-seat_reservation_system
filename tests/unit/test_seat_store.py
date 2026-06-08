import pytest
from seat_reservation_system.seat_store import SeatStore


def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2])
    
    # [수정] 예약 시 이름 뒤에 보안 PIN("1234")을 함께 넘겨줍니다.
    seat_id, name = store.reserve(1, "Alex", "1234")
    assert (seat_id, name) == (1, "Alex")

    # [유지] 상태 조회는 기존과 동일하게 (seat_id, name)을 반환하는지 확인합니다.
    seat_id, name = store.status(1)
    assert (seat_id, name) == (1, "Alex")

    # [수정] 취소 시 이름 대신 예약할 때 설정한 PIN("1234")을 넘겨줍니다.
    seat_id, name = store.cancel(1, "1234")
    assert (seat_id, name) == (1, None)


def test_stats_counts_reserved_and_available():
    store = SeatStore([1, 2, 3])
    # [수정] 통계 테스트용 예약에도 PIN("5678") 인자를 추가합니다.
    store.reserve(2, "Mina", "5678")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}


def test_cancel_with_wrong_pin_raises_error():
    """[신규 추가] 틀린 PIN 번호 입력 시 예외가 정상적으로 발생하는지 검증하는 보안 테스트"""
    store = SeatStore([1, 2])
    # "1234"로 예약 진행
    store.reserve(1, "Alex", "1234")
    
    # 엉뚱한 PIN("9999")으로 취소 시도 시 ValueError가 발생하는지 검증
    with pytest.raises(ValueError, match="Invalid security PIN"):
        store.cancel(1, "9999")