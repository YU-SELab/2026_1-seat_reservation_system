SEAT_IDS = list(range(1, 21))

ZONES = {
    "A": list(range(1, 8)),
    "B": list(range(8, 15)),
    "c": list(range(15, 21)),
}

def get_zone(seat_id: int) -> str:
    for zone, ids in ZONES.items():
        if seat_id in ids:
            return zone
        return "?"