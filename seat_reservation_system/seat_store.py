class SeatStore:
    """구역(zone) 관리를 지원하는 인메모리 좌석 예약 저장소."""

    def __init__(self, seat_ids, zones=None):
        # 좌석 번호 -> 예약자 이름 매핑 (None이면 빈 좌석).
        self._seats = {seat_id: None for seat_id in seat_ids}
        # 좌석 번호 -> 구역 이름 매핑. 구역을 사용하지 않으면 빈 dict이 되어
        # 기존 구역 없는 사용 방식도 그대로 동작함 (하위 호환).
        self._zones = dict(zones) if zones else {}

    def list_seats(self, zone=None):
        """(좌석 번호, 예약자) 쌍 목록을 반환. zone을 주면 해당 구역만 필터링."""
        if zone is None:
            return self._seats.items()
        self._require_zone(zone)
        return [
            (seat_id, name)
            for seat_id, name in self._seats.items()
            if self._zones.get(seat_id) == zone
        ]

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

    def zone_of(self, seat_id):
        """좌석이 속한 구역을 반환. 구역을 사용하지 않으면 None."""
        self._get(seat_id)  # 좌석이 존재하는지 검증
        return self._zones.get(seat_id)

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def zone_stats(self):
        """구역별 통계를 반환: {구역: {total, reserved, available}}."""
        stats = {}
        for seat_id, name in self._seats.items():
            zone = self._zones.get(seat_id)
            if zone is None:
                # 구역이 지정되지 않은 좌석은 구역 통계에서 제외.
                continue
            entry = stats.setdefault(
                zone, {"total": 0, "reserved": 0, "available": 0}
            )
            entry["total"] += 1
            if name:
                entry["reserved"] += 1
            else:
                entry["available"] += 1
        return stats

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]

    def _require_zone(self, zone):
        # 어떤 좌석도 속하지 않은 구역 이름이면 에러 처리.
        if zone not in self._zones.values():
            raise ValueError("Zone does not exist.")
