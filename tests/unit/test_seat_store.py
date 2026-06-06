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


def test_reserve_already_occupied_seat_fail():
    """다른 사람이 예약한 좌석에 예약을 시도하면 ValueError가 발생하는지 테스트"""
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")
    
    try:
        # Alex가 예약한 1번 자리에 Mina가 예약하려고 하면 에러가 발생해야 함
        store.reserve(1, "Mina") 

        # 에러가 나지 않으면 실패 처리
        assert False, "[실패] 이미 선점된 자리에 대한 예외 처리가 부족하거나, 테스트 데이터 설정이 잘못되었습니다."

    except ValueError:
        # 에러가 정상적으로 발생하면 테스트 통과
        assert True


def test_reserve_invalid_seat_id_fail():
    """시스템에 존재하지 않는 좌석 번호로 예약을 시도하면 ValueError가 발생하는지 테스트"""
    store = SeatStore([1, 2])
    
    try:
        # 100번 좌석은 없으므로 에러가 발생해야 함
        store.reserve(100, "Alex") 

        # 에러가 나지 않으면 실패 처리
        assert False, "[실패] 존재하지 않는 좌석에 대한 예외 처리가 부족하거나, 테스트 데이터 설정이 잘못되었습니다."

    except ValueError:
        # 에러가 정상적으로 발생하면 테스트 통과
        assert True