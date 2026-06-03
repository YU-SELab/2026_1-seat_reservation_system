class SeatStore:
    def __init__(self, seat_ids, zones=None):
        self._seats = {seat_id: None for seat_id in seat_ids}
        self._zones = dict(zones) if zones else {}

    def list_seats(self, zone=None):
        if zone is None:
            return self._seats.items()
        self._require_zone(zone)
        return [
            (seat_id, name)
            for seat_id, name in self._seats.items()
            if self._zones.get(seat_id) == zone
        ]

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

    def zone_of(self, seat_id):
        self._get(seat_id)
        return self._zones.get(seat_id)

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def zone_stats(self):
        stats = {}
        for seat_id, name in self._seats.items():
            zone = self._zones.get(seat_id)
            if zone is None:
                continue
            entry = stats.setdefault(
                zone, {"total": 0, "reserved": 0, "available": 0}
            )
            entry["total"] += 1
            if name:
                entry["reserved"] += 1
            else:
                entry["available"] += 1
        return stats

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]

    def _require_zone(self, zone):
        if zone not in self._zones.values():
            raise ValueError("Zone does not exist.")
