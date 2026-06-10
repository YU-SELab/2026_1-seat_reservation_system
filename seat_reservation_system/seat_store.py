MAX_NAME_LENGTH = 50


def _clean_name(name):
    # split() 으로 양끝 공백과 탭/개행 같은 공백 제어문자를 한 번에 정리함.
    cleaned = " ".join(str(name).split())
    if not cleaned:
        raise ValueError("Name must not be empty.")
    # 공백이 아닌 제어문자(\x00 등)는 split 으로 안 걸러지니 따로 막음.
    if any(ord(ch) < 32 for ch in cleaned):
        raise ValueError("Name contains control characters.")
    if len(cleaned) > MAX_NAME_LENGTH:
        raise ValueError(f"Name is too long (max {MAX_NAME_LENGTH}).")
    return cleaned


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

    def reserve_many(self, seat_ids, name):
        clean_name = _clean_name(name)

        # 같은 좌석 번호가 여러 번 들어와도 한 번만 처리하되 입력 순서는 유지함.
        unique_ids = []
        seen = set()
        for seat_id in seat_ids:
            if seat_id not in seen:
                seen.add(seat_id)
                unique_ids.append(seat_id)
        if not unique_ids:
            raise ValueError("No seats given to reserve.")

        # 1차로 전부 검사만 함. 존재하지 않거나 이미 예약된 좌석이 하나라도
        # 있으면 여기서 멈추고 실제 예약은 한 칸도 건드리지 않음(부분 예약 방지).
        taken = []
        for seat_id in unique_ids:
            if self._get(seat_id) is not None:
                taken.append(seat_id)
        if taken:
            taken_str = ", ".join(str(seat_id) for seat_id in taken)
            raise ValueError(f"Seats already reserved: {taken_str}")

        # 검사를 모두 통과했을 때만 실제로 한꺼번에 예약함.
        for seat_id in unique_ids:
            self._seats[seat_id] = clean_name
        return [(seat_id, clean_name) for seat_id in unique_ids]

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
