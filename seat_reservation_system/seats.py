# 기본 좌석 배치: 1번부터 20번까지 총 20석.
SEAT_IDS = list(range(1, 21))

# 구역 배치: 각 구역은 연속된 좌석 번호 범위를 가짐.
# A = 앞쪽 구역(1-7), B = 중간 구역(8-14), C = 뒤쪽 구역(15-20).
ZONES = {
    "A": range(1, 8),
    "B": range(8, 15),
    "C": range(15, 21),
}

# 좌석 번호 -> 구역 이름으로 바로 찾을 수 있는 조회용 테이블.
SEAT_ZONES = {
    seat_id: zone for zone, seat_ids in ZONES.items() for seat_id in seat_ids
}
