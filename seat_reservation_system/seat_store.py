import json
import os

class SeatStore:
    #filename=None 매개변수를 추가하여 실제 실행 모드와 테스트 모드(저장 안 함)를 분리하였다.
    def __init__(self, seat_ids, filename=None):
        self.filename = filename

        # 파일 경로가 주어지고 실제로 파일이 존재할 경우, JSON 데이터를 읽어와 복구한다.
        if self.filename and os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                loaded_data = json.load(f)
                # JSON은 키를 문자열로만 저장하므로, 딕셔너리 생성 시 키를 다시 정수(int)로 변환시킨다.
                self._seats = {int(seat_id): name for seat_id, name in loaded_data.items()}
    
        else:
            self._seats = {seat_id: None for seat_id in seat_ids}
    
    # 현재 좌석 예약 상태를 JSON 파일로 저장하는 함수이다.
    def _save_to_file(self):
        if not self.filename:
            return
        
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self._seats, f, ensure_ascii=False, indent=4)


    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name

        self._save_to_file()

        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None

        self._save_to_file()
        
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
