SEAT_IDS = list(range(1, 21))

def get_seat_info(seat_id):
    """좌석 번호에 따른 등급과 가격을 반환하는 함수"""
    if 1 <= seat_id <= 5:
        return "VIP", 150000
    elif 6 <= seat_id <= 20:
        return "REGULAR", 100000
    else:
        return "UNKNOWN", 0