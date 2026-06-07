class SeatStore:
    def __init__(self, seat_ids, zones=None):
        self._seats = {seat_id: None for seat_id in seat_ids}

        #좌석 id->구역명 역조회용 딕셔너리 생성
        self._zone_map = {}
        if zones:
            for zone, ids in zones.items():
                for sid in ids:
                    self._zone_map[sid] = zone

    def list_seats(self, zone=None):
        if zone is not None:
            zone=zone.upper()
            if zone not in {v for v in self._zone_map.values()}:
                raise ValueError(f"Zone '{zone}' does not exist.")
            return [(sid,name) for sid, name in self._seats.items()
                    if self._zone_map.get(sid) == zone]
        return list(self._seats.items())

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        zone = self._zone_map.get(seat_id)
        return seat_id, name, zone #예약 확인 메세지에 구역 표시를 위해 zone함께 반환

#좌석 id를 통한 구역 조회형 메서드 추가
    def get_zone(self,seat_id):
        self._get(seat_id)
        return self._zone_map.get(seat_id)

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

    def stats(self, zone=None):
        #구역 ㅍㄹ터 로직을 list_seats에 위임하여 중복을 제거함
        seats=dict(self.list_seats(zone))
        reserved = sum(1 for name in seats.values() if name)
        total = len(seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
