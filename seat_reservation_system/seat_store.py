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
    
    def check_reservation(self, name):
        """이름으로 예약된 좌석 번호를 역추적하여 반환합니다."""
        for seat_id, owner in self._seats.items():
            if owner == name:
                return seat_id
        return None

    def switch_seat(self, from_seat_id, to_seat_id):
        """기존에 예약 정보가 있는 사용자의 좌석을 변경합니다."""
        
        # 변경하려는 좌석 번호(to_seat_id)가 유효한지 확인
        if to_seat_id not in self._seats:
            raise ValueError("[오류] 존재하지 않는 좌석 번호입니다.")
            
        # to_seat_id 좌석에 이미 예약자가 있는 경우 좌석 변경이 불가능하므로 예외 처리
        if self._seats[to_seat_id] is not None:
            raise ValueError(f"[오류] {to_seat_id}번 좌석은 이미 예약된 자리입니다.")
            
        # 이동 로직 수행
        name = self._seats[from_seat_id]   # 기존 좌석의 예약자 이름 기억
        self._seats[from_seat_id] = None  # 기존 자리를 빈자리로 업데이트
        self._seats[to_seat_id] = name     # 새 자리에 예약자 이동 및 등록







  
