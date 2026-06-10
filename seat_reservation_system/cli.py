from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS
from seat_reservation_system.storage import (
    DEFAULT_PATH,
    load_reservations,
    save_reservations,
)

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
save [file]               - Save reservations to a JSON file
load [file]               - Load reservations from a JSON file
help                      - Show this help
exit                      - Exit the program"""


def run_cli():
    store = SeatStore(SEAT_IDS)
    # 시작할 때 저장된 예약 파일이 있으면 불러와 이전 상태를 복원합니다.
    try:
        if load_reservations(store):
            print(f"Loaded saved reservations from {DEFAULT_PATH}.")
    except (OSError, ValueError) as exc:
        print(f"Warning: could not load reservations: {exc}")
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
                # 예약이 바뀔 때마다 자동으로 저장해 종료 후에도 유지되게 합니다.
                save_reservations(store)
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
                save_reservations(store)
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
            elif command == "save":
                path = args[0] if args else DEFAULT_PATH
                save_reservations(store, path)
                print(f"Saved reservations to {path}.")
            elif command == "load":
                path = args[0] if args else DEFAULT_PATH
                if load_reservations(store, path):
                    print(f"Loaded reservations from {path}.")
                else:
                    print(f"No saved file found at {path}.")
            else:
                print("Unknown command. Type 'help' for commands.")
        except (ValueError, OSError) as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
