# seats.py (1번 방법)
SEAT_IDS = []

# A, B, C 구역 각각에 1번부터 20번까지 좌석 생성
for zone in ['A', 'B', 'C']:
    for seat_num in range(1, 21):
        SEAT_IDS.append((zone, seat_num))