from seat_reservation_system.seats import SEAT_INFOS, SeatInfo


class SeatStore:
    def __init__(self, seat_ids, seat_infos=None):
        self._seats = {seat_id: None for seat_id in seat_ids}
        source_infos = seat_infos if seat_infos is not None else SEAT_INFOS
        self._seat_infos = {
            seat_id: source_infos[seat_id]
            for seat_id in seat_ids
            if seat_id in source_infos
        }

    def list_seats(self):
        return self._seats.items()

    def list_seat_details(self):
        return [self.seat_detail(seat_id) for seat_id in self._seats]

    def list_seat_sections(self):
        sections = []
        current_key = None
        current_section = None

        for seat_id in self._seats:
            detail = self.seat_detail(seat_id)
            key = (detail["row_zone"], detail["column_zone"])
            if key != current_key:
                current_key = key
                current_section = {
                    "row_zone": detail["row_zone"],
                    "column_zone": detail["column_zone"],
                    "zone": detail["zone"],
                    "zone_number": detail["zone_number"],
                    "price": detail["price"],
                    "seats": [],
                }
                sections.append(current_section)
            current_section["seats"].append(detail)

        return sections

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def seat_detail(self, seat_id):
        name = self._get(seat_id)
        info = self._get_info(seat_id)
        return {
            "seat_id": seat_id,
            "name": name,
            "status": "reserved" if name else "available",
            "row_zone": info.row_zone,
            "column_zone": info.column_zone,
            "zone": info.zone_label,
            "zone_number": info.zone_number,
            "zone_seat_number": info.zone_seat_number,
            "price": info.price,
        }

    def price(self, seat_id):
        self._get(seat_id)
        return self._get_info(seat_id).price

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        reserved_revenue = sum(
            self._get_info(seat_id).price
            for seat_id, name in self._seats.items()
            if name
        )
        return {
            "total": total,
            "reserved": reserved,
            "available": total - reserved,
            "reserved_revenue": reserved_revenue,
        }

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]

    def _get_info(self, seat_id):
        if seat_id in self._seat_infos:
            return self._seat_infos[seat_id]
        return SeatInfo(
            seat_id=seat_id,
            row_zone="일반",
            column_zone="일반",
            zone_number=0,
            zone_seat_number=0,
            base_price=0,
        )
