from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seat_store import ZONES #구역정보 import

def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2],ZONES)
    seat_id, name,zone = store.reserve(1, "Alex") #zone반환값 추가
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.status(1)
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.cancel(1, "Alex")
    assert (seat_id, name) == (1, None)


def test_stats_counts_reserved_and_available():
    store = SeatStore([1, 2, 3],ZONES)
    store.reserve(2, "Mina")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}

#구역 필터로 해당 구역 좌석만 반환되는지 검증
def test_list_seats_filtered_by_zone():
    store=SeatStore([1,2,8,9], {"A":[1,2], "B":[8,9]})
    result=store.list_seats("A")
    assert all(sid in [1,2] for sid, _ in result)

#존재하지 않는 구역 입력시 ValueError 발생 검증
def test_invalid_zone_raises_error():
    store=SeatStore([1,2], {"A":[1,2]})
    try:
        store.list_seats("Z")
        assert False, "should raise"
    except ValueError:
        pass

#구역별 통계가 해당 구역 기준으로 집계되는지 검증
def test_stats_by_zone():
    store = SeatStore([1, 2, 8, 9], {"A": [1, 2], "B": [8, 9]})
    store.reserve(1, "Alex")
    result = store.stats("A")
    assert result == {"total": 2, "reserved": 1, "available": 1}    
