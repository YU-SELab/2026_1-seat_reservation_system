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
    

    # [기능 추가] : 검색 로직
    def search(self, name):
        """
        기능 설명 :
        특정 이름으로 예약된 모든 좌석 ID 목록을 반환
        key : value 형태이니, 선형 탐색으로 모든 걸 비교함
        """
        #찾은 좌석의 key(ID)를 list로 저장
        searched_seats = [
            seat_id 
            for seat_id, reserved_name in self._seats.items() 
            if reserved_name == name
                        ]
        return searched_seats #찾은 리스트 리턴 ex) [1,3,4]
        #없다면 빈 리스트가 반환되니 [] == FALSE