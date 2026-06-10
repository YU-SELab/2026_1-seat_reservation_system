class SeatStore:
    def __init__(self, seat_ids):
        # 자치 구조 설명: key는 좌석 번호(int), value는 예약자 이름(str) 또는 미예약 상태(None)
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        """현재 전체 좌석의 예약 상태 목록을 반환합니다."""
        return self._seats.items()

    def reserve(self, seat_id, name):
        """지정한 좌석 번호에 사용자의 이름으로 예약을 진행합니다."""
        current = self._get(seat_id)
        # 이미 예약된 좌석인지 검증
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id, name=None):
        """지정한 좌석의 예약을 취소합니다. 이름이 주어지면 예약자명 일치 여부를 검증합니다."""
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        # 예약자 본인이 취소하는지 이름 검증
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        """특정 좌석의 현재 예약 상태를 조회합니다."""
        return seat_id, self._get(seat_id)

    def stats(self):
        """전체, 예약됨, 예약 가능 좌석의 수 통계를 계산하여 반환합니다."""
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def search_by_name(self, name):
        """
        입력된 예약자 이름과 일치하는 좌석들을 검색하여 리스트로 반환합니다.
        부분 검색이 아닌 '정확히 일치'하는 이름만 매칭합니다.
        """
        # 좌석 데이터 구조를 순회하며 예약자 이름이 일치하는 항목만 필터링
        return [(seat_id, res_name) for seat_id, res_name in self._seats.items() if res_name == name]

    def _get(self, seat_id):
        """존재하는 좌석인지 식별하고 해당 좌석의 값을 가져오는 내부 메서드입니다."""
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]