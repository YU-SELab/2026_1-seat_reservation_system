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
    
    def reserve_adjacent_seats(self, start_seat_id, end_seat_id, reserver_name):
        # 시작 번호가 끝 좌석 번호보다 크면 올바른 범위가 아닙니다.
        if start_seat_id > end_seat_id:
            raise ValueError("Start seat must be less than or equal to end seat.")
        adjacent_seat_ids = range(start_seat_id, end_seat_id + 1)
        # 이미 예약된 좌석이 있으면 예약을 중단합니다.
        for checking_seat_id in adjacent_seat_ids:
            if self._get(checking_seat_id) is not None:
                raise ValueError("Some of the selected seats are already reserved.")
        reserved_seats = []
        # 좌석이 비어있으면 예약합니다.
        for reserving_seat_id in adjacent_seat_ids:
            self._seats[reserving_seat_id] = reserver_name
            reserved_seats.append((reserving_seat_id, reserver_name))
        return reserved_seats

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
