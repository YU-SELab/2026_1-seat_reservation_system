# 좌석 배치를 3행  7열로 배치하고 좌석 번호 부여
SEAT_ROWS = ("A", "B", "C")
SEATS_PER_ROW = 7
SEAT_IDS = [f"{row}{number}" for row in SEAT_ROWS for number in range(1, SEATS_PER_ROW + 1)]
