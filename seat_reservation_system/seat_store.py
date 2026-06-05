from datetime import datetime


class SeatStore:
    def __init__(self, seat_ids, current_time_provider=None):
        self._seats = {seat_id: None for seat_id in seat_ids}
        # 좌석별 예약 시간은 예약자 이름과 분리해서 관리한다.
        self._reserved_at = {seat_id: None for seat_id in seat_ids}
        # 테스트에서는 고정된 시간을 주입할 수 있도록 시간 생성 함수를 받는다.
        self._current_time_provider = current_time_provider or datetime.now

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        # 예약이 성공한 순간의 시간을 화면에 표시하기 쉬운 문자열로 저장한다.
        self._reserved_at[seat_id] = self._current_time_provider().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        # 예약 취소 후에는 해당 좌석의 예약 시간도 함께 초기화한다.
        self._reserved_at[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def reserved_at(self, seat_id):
        # 존재하지 않는 좌석이면 기존 좌석 조회와 같은 오류를 발생시킨다.
        self._get(seat_id)
        return self._reserved_at[seat_id]

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
