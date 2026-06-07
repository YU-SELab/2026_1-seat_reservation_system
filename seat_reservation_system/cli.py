from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
block <seat_id>           - [New] Block a seat for maintenance
unblock <seat_id>         - [New] Unblock a maintenance seat
status <seat_id>          - Show seat status
stats                     - Show summary stats
help                      - Show this help
exit                      - Exit the program"""


def _print_seat(seat_id, name):
    # 막힌 좌석일 때 출력되는 문구를 다르게 처리합니다.
    if name == "🔒 BLOCKED":
        label = "[점검 중] 예약 불가"
    elif name:
        label = f"reserved by {name}"
    else:
        label = "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")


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
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
            # --- [새로 추가된 명령어 분기] ---
            elif command == "block":
                _require_args(command, args, 1)
                seat_id = store.block(int(args[0]))
                print(f"Seat {seat_id} is now BLOCKED for maintenance.")
            elif command == "unblock":
                _require_args(command, args, 1)
                seat_id = store.unblock(int(args[0]))
                print(f"Seat {seat_id} is now UNBLOCKED and available.")
            # ----------------------------------
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                _print_seat(seat_id, name)
            elif command == "stats":
                stats = store.stats()
                print(
                    "Total: {total}, Reserved(incl. Blocked): {reserved}, Available: {available}".format(
                        **stats
                    )
                )
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")