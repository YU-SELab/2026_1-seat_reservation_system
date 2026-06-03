class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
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

    def clear_by_name(self, name):
        """
        특정 예약자 이름으로 예약된 모든 좌석을 일괄 취소합니다.
        
        Args:
            name (str): 취소할 예약자의 이름
            
        Returns:
            list: 취소된 좌석 번호 목록
            
        Raises:
            ValueError: 해당 이름으로 예약된 좌석이 없을 경우
        """
        cleared = []
        # 전체 좌석을 순회하며 주어진 이름과 일치하는 예약을 찾음
        for seat_id, current in self._seats.items():
            if current == name:
                self._seats[seat_id] = None  # 좌석 상태를 빈 상태(None)로 변경
                cleared.append(seat_id)
                
        # 취소된 내역이 하나도 없으면 에러 발생 (잘못된 이름 입력 방지)
        if not cleared:
            raise ValueError(f"No reservations found for '{name}'.")
            
        return cleared

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
