from seat_reservation_system.seats import grade_of, price_of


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

    def grade(self, seat_id):
        self._get(seat_id)
        return grade_of(seat_id)

    def price(self, seat_id):
        self._get(seat_id)
        return price_of(seat_id)

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def revenue(self):
        """Total price of all currently reserved seats, broken down by grade."""
        by_grade = {}
        total = 0
        for seat_id, name in self._seats.items():
            if not name:
                continue
            seat_grade = grade_of(seat_id)
            seat_price = price_of(seat_id)
            by_grade[seat_grade] = by_grade.get(seat_grade, 0) + seat_price
            total += seat_price
        return {"total": total, "by_grade": by_grade}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
