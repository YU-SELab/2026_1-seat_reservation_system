class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name, age_type="성인"):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
            
        # 연령별 차등 요금 계산
        if age_type == "청소년":
            price = 8000
        elif age_type == "경로":
            price = 5000
        elif age_type == "성인":
            price = 10000
        else:
            raise ValueError("알 수 없는 연령대입니다. (성인/청소년/경로 중 입력)")

        # 단순 문자열이 아닌 딕셔너리로 정보 저장
        self._seats[seat_id] = {"name": name, "age_type": age_type, "price": price}
        return seat_id, self._seats[seat_id]

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        # current가 딕셔너리로 바뀌었으므로 current["name"]으로 검사
        if name and current["name"] != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        # 딕셔너리 구조에 맞춰 통계 계산 로직 수정 및 매출액 추가
        reserved = sum(1 for data in self._seats.values() if data is not None)
        total = len(self._seats)
        total_revenue = sum(data["price"] for data in self._seats.values() if data is not None)
        return {"total": total, "reserved": reserved, "available": total - reserved, "revenue": total_revenue}
    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
