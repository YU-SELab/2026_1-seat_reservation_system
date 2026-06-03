SEAT_IDS = list(range(1, 21))

ZONES = {
    "A": range(1, 8),
    "B": range(8, 15),
    "C": range(15, 21),
}

SEAT_ZONES = {
    seat_id: zone for zone, seat_ids in ZONES.items() for seat_id in seat_ids
}
