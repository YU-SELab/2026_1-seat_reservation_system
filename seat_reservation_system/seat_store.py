from collections import deque


class SeatStore:

    def __init__(self, seat_ids):
        self._seats = {
            seat_id: None
            for seat_id in seat_ids
        }

        self._waiting_lists = {
            seat_id: deque()
            for seat_id in seat_ids
        }

    def list_seats(self):
        return self._seats.items()

    def reserve(
        self,
        seat_id,
        name
    ):
        current = self._get(seat_id)

        if current is not None:
            raise ValueError(
                "Seat is already reserved."
            )

        self._seats[seat_id] = name

        return seat_id, name

    def cancel(
        self,
        seat_id,
        name=None
    ):
        current = self._get(seat_id)

        if current is None:
            raise ValueError(
                "Seat is not reserved."
            )

        if name and current != name:
            raise ValueError(
                "Name does not match the reservation."
            )

        waiting = self._waiting_lists[seat_id]

        if waiting:
            next_user = waiting.popleft()

            self._seats[seat_id] = next_user

            return seat_id, next_user

        self._seats[seat_id] = None

        return seat_id, None

    def status(
        self,
        seat_id
    ):
        return seat_id, self._get(seat_id)

    def join_waiting_list(
        self,
        seat_id,
        name
    ):
        current = self._get(seat_id)

        if current is None:
            raise ValueError(
                "Seat is available. "
                "Reserve it directly."
            )

        waiting = self._waiting_lists[seat_id]

        if name in waiting:
            raise ValueError(
                "Already registered "
                "in waiting list."
            )

        waiting.append(name)

    def get_waiting_list(
        self,
        seat_id
    ):
        self._get(seat_id)

        return list(
            self._waiting_lists[seat_id]
        )

    def stats(self):
        total = len(self._seats)

        reserved_seats = [
            seat_id
            for seat_id, name
            in self._seats.items()
            if name is not None
        ]

        available_seats = [
            seat_id
            for seat_id, name
            in self._seats.items()
            if name is None
        ]

        reserved = len(
            reserved_seats
        )

        available = len(
            available_seats
        )

        occupancy_rate = (
            reserved / total * 100
            if total else 0.0
        )

        availability_rate = (
            available / total * 100
            if total else 0.0
        )

        if total == 0:
            status = "No seats"

        elif reserved == total:
            status = "Full"

        elif reserved == 0:
            status = "Empty"

        else:
            status = "Seats available"

        return {
            "total": total,
            "reserved": reserved,
            "available": available,
            "occupancy_rate": occupancy_rate,
            "availability_rate": availability_rate,
            "reserved_seats": reserved_seats,
            "available_seats": available_seats,
            "status": status,
        }

    def _get(
        self,
        seat_id
    ):
        if seat_id not in self._seats:
            raise ValueError(
                "Seat does not exist."
            )

        return self._seats[seat_id]