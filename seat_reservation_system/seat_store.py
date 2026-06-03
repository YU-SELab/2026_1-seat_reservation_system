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

    def fast_reserve(self, name, count=1):
        """
        주어진 개수(count)만큼 연속된 빈 좌석을 찾아 가장 앞쪽의 좌석을 예약합니다.
        
        Args:
            name (str): 예약할 사람의 이름
            count (int): 예약할 연속된 좌석의 개수 (기본값 1)
            
        Returns:
            list: 예약된 좌석 번호 목록
            
        Raises:
            ValueError: 요구하는 연속된 빈 좌석 구간이 없을 경우
        """
        # 1. 비어있는 좌석 번호만 추출하여 오름차순 정렬
        available_seats = sorted([seat_id for seat_id, current in self._seats.items() if current is None])
        
        # 2. 첫 번째 연속된 좌석 구간 찾기 및 예약
        for i in range(len(available_seats) - count + 1):
            window = available_seats[i : i + count]
            # 첫 좌석과 마지막 좌석의 번호 차이가 count - 1 이면 연속된 좌석
            if window[-1] - window[0] == count - 1:
                for seat_id in window:
                    self._seats[seat_id] = name
                return window
                
        # 3. 끝까지 찾지 못했다면 에러 발생
        raise ValueError(f"{count}개의 연속된 빈 좌석을 찾을 수 없습니다.")

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
