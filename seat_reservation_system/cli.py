from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS, seat_grade, seat_price

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
user_total <name>         - Show total price for a user's reservations
help                      - Show this help
exit                      - Exit the program"""


def run_cli():
    store = SeatStore(SEAT_IDS)
    print("Seat Reservation System CLI")
    print("Type 'help' to see available commands.")
    while True:
        try:
            raw = input("seat> ").strip()
        except EOFError:
            print()
            break
        if not raw:
            continue

        parts = raw.split()
        command, args = parts[0].lower(), parts[1:]
        if command in {"exit", "quit"}:
            break
        if command == "help":
            print(HELP_TEXT)
            continue
        try:
            if command == "list":
                for seat_id, name in store.list_seats():
                    _print_seat(seat_id, name)
            elif command == "reserve":
                _require_args(command, args, 2)

                seat_id = int(args[0])
                reserve_name = args[1]

                _, current_name = store.status(seat_id)

                if current_name:
                    print(f"Seat {seat_id}은 이미 {current_name}님이 예약한 좌석입니다.")
                    print("다른 좌석을 선택해주세요.")
                    continue

                seat_id, name = store.reserve(seat_id, reserve_name)
                _print_seat(seat_id, name)
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                _print_seat(seat_id, name)
            elif command == "stats":
                stats = store.stats()
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}".format(
                        **stats
                    )
                )
            elif command == "user_total":
                _require_args(command, args, 1)

                target_name = args[0]
                reserved_seats = []
                total_price = 0

                for seat_id, name in store.list_seats():
                    if name == target_name:
                        reserved_seats.append(seat_id)
                        total_price += seat_price(seat_id)

                if reserved_seats:
                    seat_list = ", ".join(map(str, reserved_seats))
                    print(f"{target_name}님의 예약 좌석: {seat_list}")
                    print(f"{target_name}님의 총 결제 금액: {total_price}원")
                else:
                    print(f"{target_name}님의 예약 내역이 없습니다.")
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    grade = seat_grade(seat_id)
    price = seat_price(seat_id)

    print(f"Seat {seat_id}: {label} / {grade} / {price}원")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
