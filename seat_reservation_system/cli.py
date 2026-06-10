from datetime import datetime
from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                  - List all seats
reserve <seat_id> <name> - Reserve a seat
cancel <seat_id> [name]  - Cancel a reservation
status <seat_id>         - Show seat status
stats                    - Show summary stats
help                     - Show this help
exit                     - Exit the program

reserve <seat_id> <name> [--youth] - 정식 예약
hold <seat_id> <name> [minutes]    - 임시 예약
confirm <seat_id> [--youth]        - 임시 예약 확정
"""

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
            elif command == "hold":
                _require_args(command, args, 2)
                seat_id = int(args[0])
                name = args[1]
                store.hold(seat_id, name)

            elif command == "confirm":
                _require_args(command, args, 1)
                seat_id = int(args[0])
                is_youth = "--youth" in args
                store.confirm_hold(seat_id, is_youth)
           
            elif command == "reserve":
                _require_args(command, args, 2)

                is_youth = "--youth" in args

                seat_id, info = store.reserve(int(args[0]), args[1])

                info["is_youth"] = is_youth

                _print_seat(seat_id, info)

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
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, info):
    if info is None:
        label = "Available"

    elif isinstance(info, str):
        label = f"Reserved by {info}"

    elif info.get("is_hold"):
        expire_str = info["expires_at"].strftime('%H:%M:%S')
        label = f"HELD (Expires: {expire_str})"

    else:
         discount_label = " (20% 할인 적용)" if info.get("is_youth") else ""
         label = f"Reserved by {info['name']}{discount_label}"

    print(f"Seat {seat_id}: {label}")

def _require_args(command, args, count):
    if len(args) < count:
<<<<<<< HEAD
        raise ValueError(f"Usage: {command} requires at least {count} arguments.")
=======
        raise ValueError(f"Usage: {command} requires at least {count} arguments.")
>>>>>>> d2f8069410df4fcd8ca5f8e29795c8b90d731f02
