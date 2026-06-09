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

    # [과제 추가 기능] 좌석 양도 (기존 예약을 취소하지 않고 한 번에 변경)
    def transfer(self, seat_id, old_name, new_name):
        current_user = self._get(seat_id)
        
        # 빈 자리인지 확인 (빈 자리면 양도 불가)
        if current_user == None:
            raise ValueError("해당 좌석은 빈 자리라서 양도할 수 없습니다.")
            
        # 입력한 기존 예약자 이름이 현재 예약자와 맞는지 확인
        if current_user != old_name:
            raise ValueError("기존 예약자 이름이 일치하지 않습니다.")
        
        # 조건을 통과하면 새로운 사람으로 예약자 덮어쓰기
        self._seats[seat_id] = new_name
        
        return seat_id, old_name, new_name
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
