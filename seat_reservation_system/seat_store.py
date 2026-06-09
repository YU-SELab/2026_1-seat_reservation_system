from seat_reservation_system.seats import GRADE_PRICES, SEAT_GRADES


class SeatStore:
    def __init__(self, seat_ids, seat_grades=None, grade_prices=None):
        self._seats = {seat_id: None for seat_id in seat_ids}
        self._seat_grades = seat_grades or {seat_id: SEAT_GRADES[seat_id] for seat_id in seat_ids}
        self._grade_prices = grade_prices or GRADE_PRICES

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

    def seat_grade(self, seat_id):
        self._ensure_seat_exists(seat_id)
        return self._seat_grades[seat_id]

    def seat_price(self, seat_id):
        grade = self.seat_grade(seat_id)
        return self._grade_prices[grade]

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        by_grade = {}
        for seat_id, grade in self._seat_grades.items():
            entry = by_grade.setdefault(grade, {"total": 0, "reserved": 0, "available": 0})
            entry["total"] += 1
            if self._seats[seat_id] is not None:
                entry["reserved"] += 1
            else:
                entry["available"] += 1
        return {"total": total, "reserved": reserved, "available": total - reserved, "by_grade": by_grade}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]

    def _ensure_seat_exists(self, seat_id):
        if seat_id not in self._seat_grades:
            raise ValueError("Seat does not exist.")
