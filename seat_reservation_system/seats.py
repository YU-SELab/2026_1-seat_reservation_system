from dataclasses import dataclass


FRONT_ROW_PRICE = 13000
MIDDLE_ROW_PRICE = 11000
BACK_ROW_PRICE = 9000
CENTER_ZONE_SURCHARGE = 1000
SEATS_PER_ZONE = 4


@dataclass(frozen=True)
class SeatInfo:
    seat_id: int
    row_zone: str
    column_zone: str
    zone_number: int
    zone_seat_number: int
    base_price: int
    center_surcharge: int = 0

    @property
    def price(self) -> int:
        return self.base_price + self.center_surcharge

    @property
    def zone_label(self) -> str:
        return f"{self.row_zone}/{self.column_zone}"


_ROW_ZONES = [
    ("앞", FRONT_ROW_PRICE),
    ("중간", MIDDLE_ROW_PRICE),
    ("뒤", BACK_ROW_PRICE),
]

_COLUMN_ZONES = [
    ("좌측", 0),
    ("중앙", CENTER_ZONE_SURCHARGE),
    ("우측", 0),
]


def _build_seat_infos():
    seat_infos = {}
    seat_id = 1

    for row_index, (row_zone, base_price) in enumerate(_ROW_ZONES):
        for column_index, (column_zone, center_surcharge) in enumerate(_COLUMN_ZONES):
            zone_number = row_index * len(_COLUMN_ZONES) + column_index + 1
            for zone_seat_number in range(1, SEATS_PER_ZONE + 1):
                seat_infos[seat_id] = SeatInfo(
                    seat_id=seat_id,
                    row_zone=row_zone,
                    column_zone=column_zone,
                    zone_number=zone_number,
                    zone_seat_number=zone_seat_number,
                    base_price=base_price,
                    center_surcharge=center_surcharge,
                )
                seat_id += 1

    return seat_infos


SEAT_INFOS = _build_seat_infos()
SEAT_IDS = list(SEAT_INFOS.keys())


def get_seat_info(seat_id: int) -> SeatInfo:
    try:
        return SEAT_INFOS[seat_id]
    except KeyError as exc:
        raise ValueError("Seat does not exist.") from exc
