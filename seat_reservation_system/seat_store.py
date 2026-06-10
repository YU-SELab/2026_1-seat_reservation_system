class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

        self._seat_info = {}
        for seat_id in seat_ids:
            if seat_id <= 5:
                self._seat_info[seat_id] = ("VIP", 150000)
            elif seat_id <= 15:
                self._seat_info[seat_id] = ("R", 110000)
            else:
                self._seat_info[seat_id] = ("Standard", 70000)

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
        revenue = sum(self._seat_info[seat_id][1] for seat_id, name in self._seats.items() if name)
        return {"total": total, "reserved": reserved, "available": total - reserved, "revenue": revenue}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
    
    def get_seat_info(self, seat_id):
        return self._seat_info.get(seat_id, ("Unknown", 0))
