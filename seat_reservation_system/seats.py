SEAT_IDS = list(range(1, 21))

SEAT_PRICES = {
    "일반석": 20000,
    "프리미엄석": 35000,
    "VIP석": 50000,
}


def seat_grade(seat_id):
    if 1 <= seat_id <= 10:
        return "일반석"
    elif 11 <= seat_id <= 17:
        return "프리미엄석"
    elif 18 <= seat_id <= 20:
        return "VIP석"
    else:
        return None


def seat_price(seat_id):
    grade = seat_grade(seat_id)

    if grade is None:
        return None

    return SEAT_PRICES[grade]