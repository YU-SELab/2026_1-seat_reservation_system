from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
export <format>           - Export reservations to 'csv' or 'json'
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
            elif command == "export": # export 입력 분기
                _require_args(command, args, 1)
                fmt = args[0].lower()
                if fmt == "csv": # format 확인 csv나 json이 아니라면 예외 처리
                    filename = store.export_csv()
                    print(f"Successfully exported to {filename}") 
                elif fmt == "json":
                    filename = store.export_json()
                    print(f"Successfully exported to {filename}")
                else:
                    print("Error: Format must be 'csv' or 'json'.") # foramt 오타, 지원하지 않는 형식 감지
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            # 숫자가 아닌 좌석 번호가 올 때 예외 처리
            if "invalid literal for int()" in str(exc):
                print("Error: Seat ID must be a valid integer.")
            else:
                print(f"Error: {exc}")
        except Exception as exc: #프로그램 다운 차단, csv가 열려있을때 저장시도하면 다운되는 에러 차단.
            print(f"Unexpected error occurred: {exc}")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
