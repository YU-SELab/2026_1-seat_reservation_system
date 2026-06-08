from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS
HELP_TEXT = """Commands:
list                                     - List all seats
reserve <seat_id1> <seat_id2>... <name>  - Reserve multiple seats
cancel <seat_id1> <seat_id2>... [name]   - Cancel a reservation
status <seat_id>                         - Show seat status
stats                                    - Show summary stats
help                                     - Show this help
exit                                     - Exit the program"""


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
                seat_ids = [int(x) for x in args[:-1]]
                name = args[-1]
                reserved_ids, name = store.reserve(seat_ids, name)
                for seat_id in reserved_ids:
                    _print_seat(seat_id, name)
            elif command == "cancel":
                _require_args(command, args, 1)
                if args[-1].isdigit():
                    name = None
                    seat_ids = [int(x) for x in args]
                else:
                    name = args[-1]
                    seat_ids = [int(x) for x in args[:-1]]  
                cancelled_ids, _ = store.cancel(seat_ids, name)
                for seat_id in cancelled_ids:
                    _print_seat(seat_id, None)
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


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
