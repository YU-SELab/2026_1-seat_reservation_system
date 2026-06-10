from seat_reservation_system.cli import _print_available_seats
from seat_reservation_system.seat_store import SeatStore


def test_print_available_seats_outputs_only_available_seats(capsys):
    store = SeatStore([1, 2, 3])
    store.reserve(1, "Alex")
    store.reserve(3, "Bora")

    _print_available_seats(store)

    assert capsys.readouterr().out == "Seat 2: available\n"


def test_print_available_seats_outputs_message_when_no_seats_are_available(capsys):
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")
    store.reserve(2, "Bora")

    _print_available_seats(store)

    assert capsys.readouterr().out == "No available seats.\n"