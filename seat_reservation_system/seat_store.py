import json
import os 

class SeatStore:
    def __init__(self, seat_ids, file_path = "seats.json"):
        self.file_path = file_path

        # 파일이 존재하면 파일에서 데이터를 불러옵니다.
        # 존재하지 않을 경우 초기화 후 파일을 생성합니다. 
        if os.path.exists(file_path):
            self.load_file()
        else:
            self._seats = {seat_id: None for seat_id in seat_ids}
            self.save_file()
    
    # 파일 저장
    def save_file(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self._seats, f, ensure_ascii=False, indent='\t')

    # 파일 불러오기
    def load_file(self):
        with open(self.file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            self._seats = {int(k) : v for k, v in data.items()}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name

        self.save_file()
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None

        self.save_file()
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
