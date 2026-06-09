from datetime import date as _date


def _today() -> str:
    return _date.today().isoformat()


class SeatStore:
    def __init__(self, seat_ids):
        # {seat_id: {date_str: name}}
        self._seats = {seat_id: {} for seat_id in seat_ids}

    def list_seats(self, date=None):
        d = date or _today()
        return [(seat_id, self._seats[seat_id].get(d)) for seat_id in self._seats]

    def reserve(self, seat_id, name, date=None):
        d = date or _today()
        seat = self._get(seat_id)
        if seat.get(d) is not None:
            raise ValueError("Seat is already reserved.")
        seat[d] = name
        return seat_id, name

    def cancel(self, seat_id, name=None, date=None):
        d = date or _today()
        seat = self._get(seat_id)
        current = seat.get(d)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        del seat[d]
        return seat_id, None

    def status(self, seat_id, date=None):
        d = date or _today()
        seat = self._get(seat_id)
        return seat_id, seat.get(d)

    def stats(self, date=None):
        d = date or _today()
        reserved = sum(1 for seat in self._seats.values() if seat.get(d) is not None)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
