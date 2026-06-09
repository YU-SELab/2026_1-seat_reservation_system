SEAT_IDS = list(range(1, 21))
VIP_SEAT_IDS = list(range(1, 6))
SEAT_GRADES = {seat_id: "VIP" if seat_id in VIP_SEAT_IDS else "Regular" for seat_id in SEAT_IDS}
GRADE_PRICES = {"VIP": 200, "Regular": 100}
