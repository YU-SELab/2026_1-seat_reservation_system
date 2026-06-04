class Seat:
    def __init__(self, seat_id):
        self.seat_id = seat_id
        self.is_reserved = False # 기본: 안 예약됨.
        self.reserved_by = None # 기본: 빈 자리 

    def reserve(self, name):
        if self.is_reserved: # 이미 예약된 상태라면?
            raise Exception("이미 예약된 좌석입니다.")
        self.is_reserved = True
        self.reserved_by = name

    def cancel(self, name):
        # 예약되지 않은 좌석을 취소하려 할 때 
        if not self.is_reserved:
            raise Exception("이미 빈 좌석입니다.")
        
        # 예약자 이름이 다를 때 (본인 확인)
        if self.reserved_by != name:
            raise Exception(f"예약자 본인만 취소할 수 있습니다. (현재 예약자: {self.reserved_by})")
        
        # 취소 진행 
        self.is_reserved = False
        self.reserved_by = None
