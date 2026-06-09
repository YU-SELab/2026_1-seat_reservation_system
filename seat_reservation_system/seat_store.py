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

    def find_quiet_seats(self):
        """Returns a list of seats with no adjacent reserved neighbors."""
        quiet_seats = []
        ids = sorted(self._seats.keys())
        for i in range(len(ids)):
            current_id = ids[i]
            
            if self._seats[current_id] is not None:
                continue
            
            left_is_free = True
            if i > 0:
                left_is_free = self._seats[ids[i-1]] is None
            
            right_is_free = True
            if i < len(ids) - 1:
                right_is_free = self._seats[ids[i+1]] is None
            
            if left_is_free and right_is_free:
                quiet_seats.append(current_id)
        return quiet_seats
