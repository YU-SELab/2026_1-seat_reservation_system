class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name, phone):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = {"name": name, "phone": phone}
        return seat_id, name, phone

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current["name"] != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        reserved = sum(1 for v in self._seats.values() if v)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def search(self, query):
        results = []
        for seat_id, info in self._seats.items():
            if info and (info["name"] == query or info["phone"] == query):
                results.append((seat_id, info))
        return results

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]