import json
import os

class SeatStore:
    def __init__(self, seat_ids, filename=None):
        self.filename = filename

        if self.filename and os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                loaded_data = json.load(f)
                self._seats = {int(seat_id): name for seat_id, name in loaded_data.items()}
    
        else:
            self._seats = {seat_id: None for seat_id in seat_ids}
    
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
