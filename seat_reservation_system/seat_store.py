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
    
    def change(self, current_seat_id, new_seat_id, name=None):
        # 예약된 좌석을 빈 좌석으로 변경합니다.
        current_name = self._get(current_seat_id)
        new_name = self._get(new_seat_id)
        if current_name is None:
            raise ValueError("Original seat is not reserved.")
        if new_name is not None:
            raise ValueError("Target seat is already reserved.")
        if name and current_name != name:
            raise ValueError("Reservation name does not match.")
        # 기존 좌석 정보를 지우고, 새 좌석에 기존 예약자 이름을 저장합니다.
        self._seats[current_seat_id]=None
        self._seats[new_seat_id]=current_name
        return new_seat_id, current_name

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
