# seat_reservation_system/seats.py

# 좌석 등급별 가격 정의
GRADE_PRICES = {
    "VIP": 15000,
    "Business": 11000,
    "Economy": 9000
}

# 좌석 ID별 등급 매핑 (1~20번 좌석)
SEAT_CONFIG = {}
for seat_id in range(1, 21):
    if seat_id <= 5:
        SEAT_CONFIG[seat_id] = "VIP"
    elif seat_id <= 15:
        SEAT_CONFIG[seat_id] = "Business"
    else:
        SEAT_CONFIG[seat_id] = "Economy"

# 기존 코드와의 호환성을 위한 ID 리스트
SEAT_IDS = list(SEAT_CONFIG.keys())