from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

#저장 파일 DB_FILE을 미리 선언
DB_FILE = "seats.json"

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

    # [신규 추가] : 프로그램 시작 시 저장된 파일이 있다면 자동으로 불러오기
    try:
        store.import_json(DB_FILE)
    except Exception as exc:
        # 형식이 깨진 경우 등의 에러
        print(f"Warning: Failed to load previous data ({exc})")
    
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

                # [신규 추가] : 함수로 구현한 자동 저장 기능
                _auto_save(store)
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)

                # 취소 시에도 마찬가지로 저장
                _auto_save(store)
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

# [신규 추가] : 자동 저장 기능 구현
def _auto_save(store):
    """
    기능 : 사용자에게 알리지 않고 조용히 저장, 실패 시에만 에러를 출력
    """
    try:
        store.export_json(DB_FILE)
    except Exception as exc:
        print(f"Error: Auto-save failed. Please try again. ({exc})")