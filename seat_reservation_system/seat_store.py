import random #랜덤을 불러오기 위해서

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

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]

    # [기능 추가] : 랜덤 예약 함수
    def random_reserve(self, name):
        """
        기능 설명:
        현재 비어 있는 좌석 중 무작위로 하나를 선별하여 예약
        """
        #비어있는 좌석들 ID만 리스트에 담아 불러오기
        available_seat = [
            seat_id 
            for seat_id, reserved_name in self._seats.items() 
            if reserved_name is None
        ]

        #아무것도 없다면(빈 리스트), ValueError
        if not available_seat:
            raise ValueError("No available Seats left.")
        
        #비어있는 좌석들 중 랜덤으로 선별해 선택하고 반환
        choice_seat = random.choice(available_seat)
        self._seats[choice_seat] = name
        return choice_seat, name