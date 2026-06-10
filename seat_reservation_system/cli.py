from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                           - List all seats
reserve <seat_id> <name> <phone> - Reserve a seat
cancel <seat_id> [name]        - Cancel a reservation
status <seat_id>               - Show seat status
stats                          - Show summary stats
search <name or phone>         - Search reservations by name or phone
help                           - Show this help
exit                           - Exit the program"""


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
                for seat_id, info in store.list_seats():
                    _print_seat(seat_id, info)
            elif command == "reserve":
                _require_args(command, args, 3)
                seat_id, name, phone = store.reserve(int(args[0]), args[1], args[2])
                _print_seat(seat_id, {"name": name, "phone": phone})
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, info = store.cancel(int(args[0]), name)
                _print_seat(seat_id, info)
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, info = store.status(int(args[0]))
                _print_seat(seat_id, info)
            elif command == "stats":
                stats = store.stats()
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}".format(
                        **stats
                    )
                )
            elif command == "search":
                _require_args(command, args, 1)
                results = store.search(args[0])
                if not results:
                    print(f"No reservations found for '{args[0]}'.")
                else:
                    for seat_id, info in results:
                        _print_seat(seat_id, info)
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, info):
    if info:
        print(f"Seat {seat_id}: reserved by {info['name']} ({info['phone']})")
    else:
        print(f"Seat {seat_id}: available")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")