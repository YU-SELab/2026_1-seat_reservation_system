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
                    _print_seat(seat_id, name)
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                _print_seat(seat_id, name)
            elif command == "batch":
                if len(args) < 2:
                    raise ValueError("Usage: batch <name> <seat_id1> [seat_id2] ...")
                name = args[0]
                seat_ids = [int(sid) for sid in args[1:]]
                success, failures = store.batch_reserve(seat_ids, name)

                if success:
                    print(f"Success: Reserved seats {success}")
                has_failures = False
                if 'invalid' in failures and failures['invalid']:
                    print(f"Error: Invalid seats {failures['invalid']}")
                    has_failures = True
                if 'already_reserved' in failures and failures['already_reserved']:
                    print(f"Error: Already reserved seats {failures['already_reserved']}")
                    has_failures = True
                if not success and not has_failures:
                    print("Info: No seats were processed (check input).")
            elif command == "cancel":
                if len(args) < 1:
                    raise ValueError("Usage: cancel <seat_id> [name]")
                seat_id = int(args[0])
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(seat_id, name)
                _print_seat(seat_id, "available")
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
        except Exception as exc:
            print(f"Error: Invalid input format. {exc}")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
