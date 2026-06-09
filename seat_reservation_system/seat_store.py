class SeatStore:
    def __init__(self, seat_ids):
        # 기존: {seat_id: None}
        # 변경: { (zone, seat_id): None } 구조로 저장하기 위해 초기화 방식을 바꿉니다.
        # seat_ids가 기존에 어떤 형태였는지에 따라 다를 수 있지만, 
        # 안전하게 모든 좌석에 대해 기본 구역(예: 'A') 등을 지정하거나 
        # 외부(seats.py)에서 (zone, seat_id) 형태로 넘겨준다고 가정하고 처리합니다.
        self._seats = {}
        for item in seat_ids:
            if isinstance(item, tuple) and len(item) == 2:
                # seats.py에서 이미 ('A', 1) 형태로 주는 경우
                self._seats[item] = None
            else:
                # 기존처럼 숫자만 올 경우 기본적으로 'A' 구역으로 지정
                self._seats[('A', item)] = None

    def list_seats(self):
        """(zone, seat_id, name) 형태로 리스트를 반환합니다."""
        # 딕셔너리 아이템: ((zone, seat_id), name) -> (zone, seat_id, name)
        return [(zone, seat_id, name) for (zone, seat_id), name in self._seats.items()]

    def reserve(self, zone, seat_id, name):
        """특정 구역의 좌석을 예약합니다."""
        current = self._get(zone, seat_id)
        if current is not None:
            raise ValueError(f"Seat [{zone}] {seat_id} is already reserved.")
        
        self._seats[(zone, seat_id)] = name
        return zone, seat_id, name

    def cancel(self, zone, seat_id, name=None):
        """특정 구역의 좌석 예약을 취소합니다."""
        current = self._get(zone, seat_id)
        if current is None:
            raise ValueError(f"Seat [{zone}] {seat_id} is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
            
        self._seats[(zone, seat_id)] = None
        return zone, seat_id, None

    def status(self, zone, seat_id):
        """특정 구역 좌석의 상태를 조회합니다."""
        return zone, seat_id, self._get(zone, seat_id)

    def stats(self):
        """전체 구역 좌석의 통계를 보여줍니다."""
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, zone, seat_id):
        """구역과 좌석 번호가 존재하는지 확인하고 상태를 반환합니다."""
        if (zone, seat_id) not in self._seats:
            raise ValueError(f"Seat [{zone}] {seat_id} does not exist.")
        return self._seats[(zone, seat_id)]