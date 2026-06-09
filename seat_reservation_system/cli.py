import datetime
from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list [YYYY-MM-DD]                     - List all seats (default: today)
reserve <seat_id> <name> [YYYY-MM-DD] - Reserve a seat (default: today)
cancel <seat_id> [name] [YYYY-MM-DD]  - Cancel a reservation (default: today)
status <seat_id> [YYYY-MM-DD]         - Show seat status (default: today)
stats [YYYY-MM-DD]                    - Show summary stats (default: today)
help                                  - Show this help
exit                                  - Exit the program"""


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
                date = args[0] if args else None
                if date:
                    _validate_date(date)
                for seat_id, name in store.list_seats(date):
                    _print_seat(seat_id, name)
            elif command == "reserve":
                _require_args(command, args, 2)
                date = args[2] if len(args) > 2 else None
                if date:
                    _validate_date(date)
                seat_id, name = store.reserve(int(args[0]), args[1], date)
                _print_seat(seat_id, name)
            elif command == "cancel":
                _require_args(command, args, 1)
                name, date = _parse_name_date(args[1:])
                seat_id, _ = store.cancel(int(args[0]), name, date)
                _print_seat(seat_id, None)
            elif command == "status":
                _require_args(command, args, 1)
                date = args[1] if len(args) > 1 else None
                if date:
                    _validate_date(date)
                seat_id, name = store.status(int(args[0]), date)
                _print_seat(seat_id, name)
            elif command == "stats":
                date = args[0] if args else None
                if date:
                    _validate_date(date)
                stats = store.stats(date)
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}".format(
                        **stats
                    )
                )
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _parse_name_date(args):
    """Parse optional [name] [YYYY-MM-DD] arguments for the cancel command."""
    name = None
    date = None
    if len(args) >= 1:
        if _is_date(args[0]):
            date = args[0]
        else:
            name = args[0]
            if len(args) >= 2:
                _validate_date(args[1])
                date = args[1]
    return name, date


def _is_date(s):
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _validate_date(s):
    try:
        datetime.date.fromisoformat(s)
    except ValueError:
        raise ValueError(f"Invalid date format: '{s}'. Use YYYY-MM-DD.")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
