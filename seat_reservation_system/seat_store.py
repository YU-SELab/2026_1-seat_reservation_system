from collections.abc import ItemsView, Iterable


class SeatStore:
    def __init__(self, seat_ids: Iterable[int]) -> None:
        self._seats: dict[int, str | None] = {seat_id: None for seat_id in seat_ids}

    def list_seats(self) -> ItemsView[int, str | None]:
        return self._seats.items()

    def reserve(self, seat_id: int, name: str) -> tuple[int, str]:
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id: int, name: str | None = None) -> tuple[int, None]:
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def move_reservation(
        self,
        from_seat_id: int,
        to_seat_id: int,
        name: str | None = None,
    ) -> tuple[int, str]:
        if from_seat_id == to_seat_id:
            raise ValueError("Source and destination seats must be different.")

        current = self._get(from_seat_id)
        if current is None:
            raise ValueError("Source seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        if self._get(to_seat_id) is not None:
            raise ValueError("Destination seat is already reserved.")

        self._seats[from_seat_id] = None
        self._seats[to_seat_id] = current
        return to_seat_id, current

    def status(self, seat_id: int) -> tuple[int, str | None]:
        return seat_id, self._get(seat_id)

    def stats(self) -> dict[str, int]:
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id: int) -> str | None:
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]
