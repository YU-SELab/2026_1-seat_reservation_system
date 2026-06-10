SEAT_IDS = list(range(1, 21))

# Seat grade definitions: grade name -> price per seat (won).
SEAT_GRADES = {
    "VIP": 50000,
    "R": 30000,
    "S": 20000,
}

# Map each seat id to a grade. Seats not listed here fall back to "S".
SEAT_GRADE_MAP = {
    **{seat_id: "VIP" for seat_id in range(1, 5)},
    **{seat_id: "R" for seat_id in range(5, 11)},
    **{seat_id: "S" for seat_id in range(11, 21)},
}


def grade_of(seat_id):
    return SEAT_GRADE_MAP.get(seat_id, "S")


def price_of(seat_id):
    return SEAT_GRADES[grade_of(seat_id)]
