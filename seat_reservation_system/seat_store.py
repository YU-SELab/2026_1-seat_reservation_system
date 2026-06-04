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
    
    def reserve_multiple(self, seat_ids, name):
        for seat_id in seat_ids:
            current = self._get(seat_id)
            if current is not None:
                raise ValueError(f"Seat {seat_id} is already reserved. Transaction cancelled.")

        for seat_id in seat_ids:
            self._seats[seat_id] = name
            
        return seat_ids, name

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

    def find_by_name(self, name):
        found = []
        search_target = name.lower()
        for seat_id, reserved_name in self._seats.items():
            # 좌석이 예약되어 있고, 예약자 이름에 검색어가 포함되어 있는지 확인
            if reserved_name and search_target in reserved_name.lower():
                found.append((seat_id, reserved_name))
        return found

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
