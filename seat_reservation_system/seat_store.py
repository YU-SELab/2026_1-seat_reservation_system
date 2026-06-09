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

def get_zone(self, seat_id):
        try:
            sid = int(seat_id)
            if 1 <= sid <= 5:
                return "VIP"
            else:
                return "General"
        except ValueError:
            return "General"

    def zone_stats(self):
        stats = {
            "VIP": {"total": 0, "reserved": 0},
            "General": {"total": 0, "reserved": 0}
        }
        
        for seat_id, name in self._seats.items():
            zone = self.get_zone(seat_id)
            if zone in stats:
                stats[zone]["total"] += 1
                if name is not None:
                    stats[zone]["reserved"] += 1
                    
        return stats