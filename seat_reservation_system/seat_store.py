class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}
        # Each entry is (seat_id, prev_value, new_value).
        self._undo_stack = []
        self._redo_stack = []

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._apply(seat_id, current, name)
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._apply(seat_id, current, None)
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def undo(self):
        if not self._undo_stack:
            raise ValueError("Nothing to undo.")
        seat_id, prev_value, new_value = self._undo_stack.pop()
        self._seats[seat_id] = prev_value
        self._redo_stack.append((seat_id, prev_value, new_value))
        return seat_id, prev_value

    def redo(self):
        if not self._redo_stack:
            raise ValueError("Nothing to redo.")
        seat_id, prev_value, new_value = self._redo_stack.pop()
        self._seats[seat_id] = new_value
        self._undo_stack.append((seat_id, prev_value, new_value))
        return seat_id, new_value

    def _apply(self, seat_id, prev_value, new_value):
        self._seats[seat_id] = new_value
        self._undo_stack.append((seat_id, prev_value, new_value))
        # A brand new action invalidates the redo history.
        self._redo_stack.clear()

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
