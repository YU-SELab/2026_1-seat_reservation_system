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

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
    
    def search_by_name(self, name):
            """입력받은 이름으로 예약된 모든 좌석 번호 리스트를 반환합니다."""
            if not name:
                raise ValueError("Name cannot be empty.")
            
            # 원본 구조에 맞게 self._seats.items()를 돌면서 이름이 일치하는 좌석 번호만 추출
            reserved_seats = [seat_id for seat_id, reserved_name in self._seats.items() if reserved_name == name]
            return reserved_seats
