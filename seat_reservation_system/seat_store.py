from .seats import Seat

class SeatStore:
    # 딕셔너리 값 초기화 
    def __init__(self, seat_ids):
        self._seats = {seat_id: Seat(seat_id) for seat_id in seat_ids}

    # Seat 객체 정보 반환 
    def list_seats(self):
        return [
            (s.seat_id, s.reserved_by)
            for s in self._seats.values()
        ]
    
    # Seat 예약 
    def reserve(self, seat_id, name):
        seat = self._get_seat_obj(seat_id)
        seat.reserve(name)
        return seat_id, name
    
    # Seat 예약 취소 
    def cancel(self, seat_id, name):
        seat = self._get_seat_obj(seat_id)
        seat.cancel(name)
        return seat_id, None
    
    # 좌석 번호, 그 좌석 예약자 반환 
    def status(self, seat_id):
        seat = self._get_seat_obj(seat_id)
        return seat_id, seat.reserved_by
    
    # 예약자 이름으로 좌석 찾기
    def find_by_name(self, name):
        return [
            (s.seat_id, s.reserved_by)
            for s in self._seats.values()
            if s.reserved_by == name
        ]
    
    # 전체 좌석수, 예약된 좌석 수, 이용 가능한 좌석 수 반환 
    def stats(self):
        reserved = sum(1 for s in self._seats.values() if s.is_reserved)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    # Seat 객체를 가져옴.
    def _get_seat_obj(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("존재하지 않는 좌석입니다.")
        return self._seats[seat_id]

    

    