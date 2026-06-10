class SeatStore:
    AREA_RANGES = {
        "A": range(1, 8),
        "B": range(8, 15),
        "C": range(15, 21),
    }

    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def list_areas(self):
        areas = []

        for area_name, seat_range in self.AREA_RANGES.items():
            seat_ids = [seat_id for seat_id in seat_range if seat_id in self._seats]
            total = len(seat_ids)
            available = sum(1 for seat_id in seat_ids if self._seats[seat_id] is None)

            areas.append(
                {
                    "name": area_name,
                    "start": min(seat_ids),
                    "end": max(seat_ids),
                    "total": total,
                    "available": available,
                }
            )

        return areas

    def list_area_seats(self, area_name):
        area_key = area_name.upper()

        if area_key not in self.AREA_RANGES:
            raise ValueError("Area does not exist. Type 'areas' to see available areas.")

        area_seat_ids = self.AREA_RANGES[area_key]
        return [
            (seat_id, self._seats[seat_id])
            for seat_id in area_seat_ids
            if seat_id in self._seats
        ]

    def recommend_seat(self, area_name):
        area_key = area_name.upper()

        if area_key not in self.AREA_RANGES:
            raise ValueError("Area does not exist. Type 'areas' to see available areas.")

        for seat_id in self.AREA_RANGES[area_key]:
            if seat_id in self._seats and self._seats[seat_id] is None:
                return seat_id

        raise ValueError("There are no available seats in this area.")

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