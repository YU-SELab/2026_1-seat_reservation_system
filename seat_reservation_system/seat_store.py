class SeatStore:
    """좌석의 예약 상태를 관리하는 인메모리 저장소입니다."""
    def __init__(self, seat_ids):
        # 각 좌석 ID를 키로 하고 예약자 이름을 값으로 하는 딕셔너리 초기화 (빈 좌석은 기본값 None)
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        """전체 좌석 목록과 예약 상태를 반환합니다."""
        return self._seats.items()

    def reserve(self, seat_id, name):
        """특정 좌석을 지정된 이름으로 예약합니다."""
        current = self._get(seat_id)
        # 이미 예약된 좌석은 중복 예약할 수 없도록 막습니다.
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id, name=None):
        """특정 좌석의 예약을 취소합니다. 이름이 주어지면 실제 예약자와 일치하는지 확인합니다."""
        current = self._get(seat_id)
        # 빈 좌석은 취소할 수 없습니다.
        if current is None:
            raise ValueError("Seat is not reserved.")
        # 예약자 이름이 명시된 경우, 실제 예약자와 일치해야만 취소를 허용합니다.
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        """특정 좌석의 예약 상태(예약자 이름 또는 None)를 반환합니다."""
        return seat_id, self._get(seat_id)

    def search(self, name):
        """예약자 이름으로 예약된 좌석 목록을 검색합니다. (대소문자 구분 없이 부분 일치 검색)"""
        name_lower = name.lower()
        return [(seat_id, res_name) for seat_id, res_name in self._seats.items() if res_name and name_lower in res_name.lower()]

    def stats(self):
        """전체 좌석의 총 개수, 예약된 수, 예약 가능한 빈 좌석 수를 계산하여 반환합니다."""
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        """내부 헬퍼 메서드: 좌석 번호가 유효한지 검사하고 예약 상태를 반환합니다."""
        # 시스템에 존재하지 않는 잘못된 좌석 번호에 대한 접근을 차단합니다.
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
