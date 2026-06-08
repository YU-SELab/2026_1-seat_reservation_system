# seat_reservation_system/seat_store.py
from seat_reservation_system.seats import SEAT_CONFIG, GRADE_PRICES

class SeatStore:
    def __init__(self, seat_ids):
        # 구조: {seat_id: {"name": 예약자명, "grade": 등급, "price": 가격}}
        self._seats = {
            seat_id: {
                "name": None, 
                "grade": SEAT_CONFIG[seat_id], 
                "price": GRADE_PRICES[SEAT_CONFIG[seat_id]]
            }
            for seat_id in seat_ids
        }

    def list_seats(self):
        # (seat_id, seat_info_dict) 형태로 반환
        return self._seats.items()

    def reserve(self, seat_id, name):
        seat = self._get(seat_id)
        if seat["name"] is not None:
            raise ValueError("Seat is already reserved.")
        seat["name"] = name
        return seat_id, seat

    def cancel(self, seat_id, name=None):
        seat = self._get(seat_id)
        if seat["name"] is None:
            raise ValueError("Seat is not reserved.")
        if name and seat["name"] != name:
            raise ValueError("Name does not match the reservation.")
        seat["name"] = None
        return seat_id, seat

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        total = len(self._seats)
        reserved = sum(1 for seat in self._seats.values() if seat["name"])
        
        # 현재 예약된 좌석들의 총 매출 계산
        total_sales = sum(seat["price"] for seat in self._seats.values() if seat["name"])
        
        return {
            "total": total, 
            "reserved": reserved, 
            "available": total - reserved,
            "sales": total_sales
        }

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]