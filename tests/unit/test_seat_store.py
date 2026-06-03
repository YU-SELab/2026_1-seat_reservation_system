# 1. 테스트 파일 맨 위에 아래 내용을 확인하고 수정하세요
from seat_reservation_system.seat_store import SeatStore

# 2. 그 다음 기존 테스트 코드들을 아래처럼 '비밀번호 인자'를 추가해서 수정하세요
def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2])
    # 비밀번호 "1234" 추가
    seat_id, name = store.reserve(1, "Alex", "1234") 
    assert seat_id == 1
    assert name == "Alex"
    
    # cancel 할 때도 "1234" 추가
    seat_id, name = store.cancel(1, "1234") 
    assert seat_id == 1
    assert name is None

def test_stats_counts_reserved_and_available():
    store = SeatStore([1, 2, 3])
    # 비밀번호 "1234" 추가
    store.reserve(2, "Mina", "1234") 
    stats = store.stats()
    assert stats["total"] == 3
    assert stats["reserved"] == 1
    assert stats["available"] == 2