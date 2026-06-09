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

    def change_seat(self, name, old_seat_id, new_seat_id):
        current = self._get(old_seat_id)

        if current != name:
            raise ValueError(
                "The seat is not reserved by the specified user."
            )

        if old_seat_id == new_seat_id:
            raise ValueError(
                "New seat must be different from current seat."
            )

        if self._get(new_seat_id) is not None:
            raise ValueError(
                "New seat is already reserved."
            )

        self._seats[old_seat_id] = None
        self._seats[new_seat_id] = name

        return old_seat_id, new_seat_id, name