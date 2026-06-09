class SeatStore:
    # [독창적 설정] 1인당 최대로 예약할 수 있는 좌석 개수 제한 (기본값: 2개)
    MAX_RESERVATION_LIMIT = 2

    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        """[사재기 방지 기능] 동일한 이름으로 예약된 좌석 수를 검증합니다."""
        # 1단계: 기존 좌석 예약 여부 먼저 확인
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")

        # 2단계: 현재 전체 좌석 중 해당 사용자가 몇 개를 선점했는지 카운트
        current_reserved_count = sum(1 for reserved_name in self._seats.values() if reserved_name == name)
        
        # 설정된 한도(2개)를 초과하려고 하면 예약 차단
        if current_reserved_count >= self.MAX_RESERVATION_LIMIT:
            raise ValueError(f"사재기 방지: 1인당 최대 {self.MAX_RESERVATION_LIMIT}개까지만 예약 가능합니다.")
            
        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]