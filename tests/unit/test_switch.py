import pytest
from seat_reservation_system.seat_store import SeatStore

def test_check_reservation_and_move_success():
    """이름으로 좌석을 확인하고 정상적으로 이동하는지 테스트"""
    store = SeatStore([1, 2, 3])
    store.reserve(1, "홍길동")
    
    # 1. 이름으로 기존 좌석 번호 찾기 검증
    from_seat_id = store.check_reservation("홍길동")
    assert from_seat_id == 1
    
    # 2. 찾은 번호와 새 번호로 이동 실행
    store.switch_seat(from_seat_id, 3)
    
    assert store._seats[1] is None       # 원래 자리는 비어있어야 함
    assert store._seats[3] == "홍길동"   # 새 자리에 홍길동이 저장되어야 함

def test_check_reservation_not_found():
    """예약 정보가 없는 이름을 검색했을 때 None을 반환하는지 테스트"""
    store = SeatStore([1, 2, 3])
    store.reserve(1, "홍길동")
    
    from_seat_id = store.check_reservation("오소이")
    assert from_seat_id is None

def test_move_seat_occupied_fail():
    """이미 다른 사람이 예약한 자리로 변경을 시도할 때 에러가 나는지 테스트"""
    store = SeatStore([1, 2, 3])
    store.reserve(1, "홍길동")
    store.reserve(2, "오소이")
    
    # 홍길동(1번)을 오소이(2번) 자리로 옮기려고 하면 ValueError가 발생해야 함
    with pytest.raises(ValueError):
        store.switch_seat(1, 2)

def test_move_seat_invalid_id_fail():
    """존재하지 않는 좌석 번호로 변경을 시도할 때 에러가 나는지 테스트"""
    store = SeatStore([1, 2, 3])
    store.reserve(1, "홍길동")
    
    # 99번 좌석은 없으므로 ValueError가 발생해야 함
    with pytest.raises(ValueError):
        store.switch_seat(1, 99)