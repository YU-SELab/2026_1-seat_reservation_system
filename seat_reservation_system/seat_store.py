class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            if current == "🔒 BLOCKED":
                raise ValueError("Seat is blocked for maintenance.")
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if current == "🔒 BLOCKED":
            raise ValueError("Seat is blocked, cannot cancel reservation.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        # 잠긴 좌석도 일단 예약된 좌석(사용 불가)으로 카운트합니다.
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]

    # --- [새로 추가된 기능] 점검 좌석 막기/풀기 ---
    def block(self, seat_id):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved or blocked.")
        self._seats[seat_id] = "🔒 BLOCKED"
        return seat_id

    def unblock(self, seat_id):
        current = self._get(seat_id)
        if current != "🔒 BLOCKED":
            raise ValueError("Seat is not blocked.")
        self._seats[seat_id] = None
        return seat_id