class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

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

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def calculate_price(self, seat_id, discount_type="none"):
        self._get(seat_id)

        base_price = 10000
        discounts = {
            "none": 0,
            "student": 20,
            "child": 30,
            "senior": 30,
        }

        if discount_type not in discounts:
            raise ValueError("Discount type must be one of: none, student, child, senior.")

        discount_rate = discounts[discount_type]
        final_price = int(base_price * (100 - discount_rate) / 100)

        return {
            "seat_id": seat_id,
            "base_price": base_price,
            "discount_type": discount_type,
            "discount_rate": discount_rate,
            "final_price": final_price,
        }

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
