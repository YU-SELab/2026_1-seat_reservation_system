from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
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
                    _print_seat(
                        seat_id,
                        name,
                        store.seat_grade(seat_id),
                        store.seat_price(seat_id),
                    )
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                _print_seat(
                    seat_id,
                    name,
                    store.seat_grade(seat_id),
                    store.seat_price(seat_id),
                )
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(
                    seat_id,
                    name,
                    store.seat_grade(seat_id),
                    store.seat_price(seat_id),
                )
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                _print_seat(
                    seat_id,
                    name,
                    store.seat_grade(seat_id),
                    store.seat_price(seat_id),
                )
            elif command == "stats":
                stats = store.stats()
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}".format(
                        **stats
                    )
                )
                for grade, grade_stats in stats["by_grade"].items():
                    print(
                        f"{grade}: total={grade_stats['total']}, "
                        f"reserved={grade_stats['reserved']}, "
                        f"available={grade_stats['available']}"
                    )
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name, grade, price):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {grade} (${price}) - {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
