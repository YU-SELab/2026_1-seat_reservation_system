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

    #한 번에 예약하는 기능 추가
    def reserve_multi(self, seat_ids, name):
        #예약하려는 모든 좌석이 예약 가능한지 판별
        for seat_id in seat_ids:
            current = self._get(seat_id)
            if current is not None:
                raise ValueError(f"Seat {seat_id} is already reserved.")
        #예약 가능하다면 한 번에 예약 처리
        for seat_id in seat_ids:
            self._seats[seat_id] = name
        return seat_ids, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    #한 번에 예약 취소하는 기능 추가
    def cancel_multi(self, seat_ids, name=None):
        #예약한 모든 좌석 검증
        for seat_id in seat_ids:
            current = self._get(seat_id)
            if current is None:
                raise ValueError(f"Seat {seat_id} is not reserved.")
            if name and current != name:
                raise ValueError(f"Name does not match the reservation for seat {seat_id}")
        #한 번에 취소 처리
        for seat_id in seat_ids:
            self._seats[seat_id] = None
        return seat_ids, None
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
