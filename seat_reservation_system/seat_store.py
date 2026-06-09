import random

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

    def reserve_random(self, name):
        """비어 있는 좌석 중 하나를 무작위로 골라 예약하고 (좌석ID, 이름)을 반환한다.

        빈 좌석이 하나도 없으면 ValueError를 발생시킨다.
        self._seats는 {좌석ID: 예약자이름 또는 None} 구조이므로,
        값이 None인 키만 빈 좌석 후보가 된다.
        """
        # 예약자(값)가 None인 좌석 ID만 후보로 추림
        empty = [seat_id for seat_id, name_ in self._seats.items() if name_ is None]
        if not empty:
            raise ValueError("No available seats.")  # 만석
        seat_id = random.choice(empty)   # 후보 중 무작위 1개 선택
        self._seats[seat_id] = name      # 선택한 좌석에 예약자 기록(상태 변경)
        return seat_id, name

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
