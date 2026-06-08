class SeatStore:
    def __init__(self, seat_ids):
        # 기존: {seat_id: None}
        # 변경: {seat_id: {"name": None, "pin": None}} 구조로 초기화하여 보안 데이터 저장 공간 확보
        self._seats = {seat_id: {"name": None, "pin": None} for seat_id in seat_ids}

    def list_seats(self):
        # CLI 진입점에서 (seat_id, name) 형태의 루프를 돌기 때문에 기존 인터페이스 형식 유지
        return [(seat_id, info["name"]) for seat_id, info in self._seats.items()]

    def reserve(self, seat_id, name, pin):
        """[보안 기능 확장] 예약 시 고유 PIN 번호를 함께 등록합니다."""
        current_info = self._get(seat_id)
        if current_info["name"] is not None:
            raise ValueError("Seat is already reserved.")
        
        # 이름과 PIN 번호를 매핑하여 저장
        self._seats[seat_id] = {"name": name, "pin": pin}
        return seat_id, name

    def cancel(self, seat_id, pin):
        """[보안 기능 확장] 기존 name 검증 대신, 필수 인자인 pin을 대조하여 검증합니다."""
        current_info = self._get(seat_id)
        if current_info["name"] is None:
            raise ValueError("Seat is not reserved.")
        
        # 입력된 PIN 번호가 예약 당시 등록한 PIN과 일치하는지 검증
        if current_info["pin"] != pin:
            raise ValueError("Invalid security PIN. Action denied.")
        
        # 검증 통과 시 좌석 초기화
        self._seats[seat_id] = {"name": None, "pin": None}
        return seat_id, None

    def status(self, seat_id):
        # 외부에는 예약자 이름만 공개하고 PIN 정보는 철저히 은닉
        current_info = self._get(seat_id)
        return seat_id, current_info["name"]

    def stats(self):
        # info["name"]이 존재하는 좌석 개수를 카운트
        reserved = sum(1 for info in self._seats.values() if info["name"])
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
