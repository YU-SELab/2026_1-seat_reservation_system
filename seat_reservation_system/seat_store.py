class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def get_grade(self, seat_id):
        """[신규 기능] 좌석 번호에 따라 등급을 반환 (1~5: VIP, 나머지: Normal)"""
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return "VIP" if 1 <= seat_id <= 5 else "Normal"

    def list_seats(self, grade_filter=None):
        """[신규 기능 반영] grade_filter가 지정되면 해당 등급의 좌석만 필터링하여 반환"""
        results = []
        for seat_id, name in self._seats.items():
            current_grade = self.get_grade(seat_id)
            if grade_filter and current_grade.lower() != grade_filter.lower():
                continue
            results.append((seat_id, name, current_grade))
        return results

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