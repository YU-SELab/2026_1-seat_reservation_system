class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}
        self._waitlist = {seat_id: [] for seat_id in seat_ids}  # 대기자 리스트 추가

    def list_seats(self):
        result = []
        for seat_id, name in self._seats.items():
            result.append((seat_id, name, self._waitlist[seat_id]))
        return result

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
        waitlist = self._waitlist[seat_id]
        return seat_id, None, waitlist  # 취소 시 대기자 목록 반환

    def status(self, seat_id):
        return seat_id, self._get(seat_id), self._waitlist[seat_id]

    def wait(self, seat_id, name):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is available. Just reserve it.")
        if name in self._waitlist[seat_id]:
            raise ValueError("Already in waitlist.")
        self._waitlist[seat_id].append(name)
        return seat_id, name

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]