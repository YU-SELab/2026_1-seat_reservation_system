import hashlib

class SeatStore:
    def __init__(self, seat_ids):
        # 각 좌석에 이름과 비밀번호를 저장할 공간을 만듭니다.
        self._seats = {seat_id: {"name": None, "password": None} for seat_id in seat_ids}

    def _hash_password(self, password):
        # 비밀번호를 암호화(해싱)합니다.
        return hashlib.sha256(password.encode()).hexdigest()

    def list_seats(self):
        # 좌석 목록을 보여줄 때 예약자 이름만 노출되도록 반환
        return {seat_id: info["name"] for seat_id, info in self._seats.items()}.items()

    def reserve(self, seat_id, name, password):
        if seat_id not in self._seats:
            raise ValueError("좌석이 존재하지 않습니다.")
        if self._seats[seat_id]["name"] is not None:
            raise ValueError("이미 예약된 좌석입니다.")
        
        # 이름과 암호화된 비밀번호 저장
        self._seats[seat_id] = {
            "name": name, 
            "password": self._hash_password(password)
        }
        return seat_id, name

    def cancel(self, seat_id, password):
        if seat_id not in self._seats:
            raise ValueError("좌석이 존재하지 않습니다.")
        if self._seats[seat_id]["name"] is None:
            raise ValueError("예약된 좌석이 아닙니다.")
        
        # 예약 시 설정한 비밀번호와 일치하는지 확인
        if self._seats[seat_id]["password"] != self._hash_password(password):
            raise ValueError("비밀번호가 일치하지 않아 취소할 수 없습니다.")
        
        # 예약 정보 초기화
        self._seats[seat_id] = {"name": None, "password": None}
        return seat_id, None

    def status(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("좌석이 존재하지 않습니다.")
        return seat_id, self._seats[seat_id]["name"]

    def stats(self):
        reserved = sum(1 for info in self._seats.values() if info["name"])
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}