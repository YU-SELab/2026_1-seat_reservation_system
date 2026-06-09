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

    def swap(self, seat_id_a, seat_id_b):
        if seat_id_a == seat_id_b:
            raise ValueError("Cannot swap a seat with itself.")
        name_a = self._get(seat_id_a)
        name_b = self._get(seat_id_b)
        if name_a is None:
            raise ValueError(f"Seat {seat_id_a} is not reserved.")
        if name_b is None:
            raise ValueError(f"Seat {seat_id_b} is not reserved.")
        self._seats[seat_id_a], self._seats[seat_id_b] = name_b, name_a
        return (seat_id_a, name_b), (seat_id_b, name_a)

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]