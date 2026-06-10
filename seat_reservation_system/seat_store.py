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

    def to_dict(self):
        # JSON 키는 문자열이어야 하므로 좌석 번호를 문자열로 바꿔 저장합니다.
        return {"seats": {str(seat_id): name for seat_id, name in self._seats.items()}}

    def load_dict(self, data):
        # 저장된 좌석 정보를 현재 좌석 상태로 되돌립니다.
        # (문자열 키로 저장된 좌석 번호를 다시 정수로 변환)
        seats = data.get("seats", {})
        self._seats = {int(seat_id): name for seat_id, name in seats.items()}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
