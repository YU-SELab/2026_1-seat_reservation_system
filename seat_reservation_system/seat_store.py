MAX_RESERVATIONS_PER_USER = 4


class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        if self._count_reserved_by(name) >= MAX_RESERVATIONS_PER_USER:
            raise ValueError(
                f"1인당 최대 {MAX_RESERVATIONS_PER_USER}석까지만 예약할 수 있습니다."
            )
        self._seats[seat_id] = name
        return seat_id, name

    def auto_reserve(self, name):
        if self._count_reserved_by(name) >= MAX_RESERVATIONS_PER_USER:
            raise ValueError(
                f"1인당 최대 {MAX_RESERVATIONS_PER_USER}석까지만 예약할 수 있습니다."
            )

        available_seats = [seat_id for seat_id, reserved_name in self._seats.items() if reserved_name is None]
        if not available_seats:
            raise ValueError("예약 가능한 좌석이 없습니다.")

        seat_id = min(available_seats)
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

    def _count_reserved_by(self, name):
        return sum(1 for reserved_name in self._seats.values() if reserved_name == name)
