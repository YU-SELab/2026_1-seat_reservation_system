class SeatStore:
    def __init__(self, seat_config):
        self._config = seat_config
        self._seats = {seat_id: None for seat_id in seat_config.keys()}

    def list_seats(self):
        # 좌석 ID, 예약자 이름, 등급, 가격을 함께 반환
        return [
            (seat_id, name, self._config[seat_id]["tier"], self._config[seat_id]["price"])
            for seat_id, name in self._seats.items()
        ]

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        
        # 예약된 좌석의 등급과 가격 정보를 함께 반환
        tier = self._config[seat_id]["tier"]
        price = self._config[seat_id]["price"]
        return seat_id, name, tier, price

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        tier = self._config[seat_id]["tier"]
        price = self._config[seat_id]["price"]
        return seat_id, self._get(seat_id), tier, price

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]