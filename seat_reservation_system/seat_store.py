from datetime import datetime, timedelta
class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name, is_youth=False):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        
        self._seats[seat_id] = {
            "name": name,
            "is_hold": False,
            "is_youth": is_youth,
            "expires_at": None
        }
        return seat_id, self._seats[seat_id]

    def hold(self, seat_id, name, duration_minutes=5):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")

        self._seats[seat_id] = {
            "name": name,
            "is_hold": True,
            "is_youth": False,
            "expires_at": datetime.now() + timedelta(minutes=duration_minutes)
        }

    def confirm_hold(self, seat_id, is_youth=False):
        current = self._get(seat_id)

        if current is None or not isinstance(current, dict) or not current.get("is_hold"):
            raise ValueError("No valid hold exists.")

        current["is_hold"] = False
        current["is_youth"] = is_youth
        current["expires_at"] = None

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
