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
        if name is not None and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id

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

    def batch_reserve(self, seat_ids, name):
        success = []
        failures = {}
        requested_seats = set(seat_ids)

        invalid_seats = requested_seats - set(self._seats.keys())
        if invalid_seats:
            failures['invalid'] = list(invalid_seats)

        reserved_seats = {sid for sid, name in self._seats.items() if name}
        already_reserved = requested_seats & reserved_seats
        if already_reserved:
            failures['already_reserved'] = list(already_reserved)

        available_to_reserve = requested_seats - invalid_seats - already_reserved
        for seat_id in available_to_reserve:
            self._seats[seat_id] = name
            success.append(seat_id)

        return success, failures
