class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: "AVAILABLE" for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        if self._seats[seat_id] != "AVAILABLE":
            raise ValueError("Seat is already reserved.")

        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id, name=None):
        if self._seats[seat_id] == "AVAILABLE":
            raise ValueError("Seat is not reserved.")

        if name and self._seats[seat_id] != name:
            raise ValueError("Name does not match reservation.")

        self._seats[seat_id] = "AVAILABLE"
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._seats[seat_id]

    def stats(self):
        total = len(self._seats)
        reserved = sum(1 for v in self._seats.values() if v != "AVAILABLE")

        return {
            "total": total,
            "reserved": reserved,
            "available": total - reserved,
            "rate": round(reserved / total * 100, 1),
        }

    def suggest_and_reserve(self, name):
        for seat_id, status in self._seats.items():
            if status == "AVAILABLE":
                self._seats[seat_id] = name
                return seat_id, name

        raise ValueError("No available seats.")

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]