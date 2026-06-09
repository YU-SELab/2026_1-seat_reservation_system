class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def seat_ids(self):
        return list(self._seats)

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("이미 예약된 좌석입니다.")
        self._seats[seat_id] = name
        return seat_id, name

    def reserve_many(self, seat_ids, name):
        for seat_id in seat_ids:
            current = self._get(seat_id)
            if current is not None:
                raise ValueError(f"좌석 {seat_id}은 이미 예약되어 있습니다.")

        for seat_id in seat_ids:
            self._seats[seat_id] = name
        return [(seat_id, name) for seat_id in seat_ids]

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("예약되지 않은 좌석입니다.")
        if not name:
            raise ValueError("예약자 이름을 입력해 주세요.")
        if name and current != name:
            raise ValueError("예약자 이름이 일치하지 않습니다.")
        self._seats[seat_id] = None
        return seat_id, None

    def cancel_many(self, seat_ids, name=None):
        for seat_id in seat_ids:
            current = self._get(seat_id)
            if current is None:
                raise ValueError(f"좌석 {seat_id}은 예약되지 않았습니다.")
            if not name:
                raise ValueError("예약자 이름을 입력해 주세요.")
            if current != name:
                raise ValueError(f"좌석 {seat_id}의 예약자 이름이 일치하지 않습니다.")

        for seat_id in seat_ids:
            self._seats[seat_id] = None
        return [(seat_id, None) for seat_id in seat_ids]

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("존재하지 않는 좌석입니다.")
        return self._seats[seat_id]
