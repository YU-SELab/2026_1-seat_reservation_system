class SeatStore:
    #VIP석과 일반석 등급 추가 및 가격 추가
    def __init__(self, seat_ids):
        self._seats = {}
        for seat_id in seat_ids:
            if 1 <= seat_id <= 10:
                grade = "VIP"
                price = 20000
            else:
                grade = "Regular"
                price = 10000
                
            self._seats[seat_id] = {
                "name": None,
                "grade": grade,
                "price": price
            }

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id]["name"] = name # 예약 시 이름만 변경하도록 변경
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id]["name"] = None # 취소 시 이름만 변경하도록 변경
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        reserved = sum(1 for info in self._seats.values() if info["name"])
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]["name"]
# 이름으로 검색 기능 추가
    def find_seat_by_name(self, name):
        results = []
        for seat_id, info in self._seats.items():
            if info['name'] == name:
                results.append({"seat_id": seat_id, "grade": info["grade"]})
        return results