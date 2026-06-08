from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

# HELP_TEXT에 신규 명령어 사용법을 명시했습니다.
HELP_TEXT = """Commands:
list [vip|normal]         - List all seats or filter by grade
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
help                      - Show this help
exit                      - Show this program"""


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
                # [신규 기능] 인자가 입력되었다면 등급 필터(vip 또는 normal)로 사용
                grade_filter = args[0] if len(args) > 1 else (args[0] if len(args) == 1 else None)
                
                # 입력된 필터가 올바른지 검증
                if grade_filter and grade_filter.lower() not in {"vip", "normal"}:
                    print("Invalid grade. Use 'list vip' or 'list normal'.")
                    continue
                
                for seat_id, name, grade in store.list_seats(grade_filter):
                    _print_seat_with_grade(seat_id, name, grade)
                    
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                grade = store.get_grade(seat_id)
                _print_seat_with_grade(seat_id, name, grade)
                
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                grade = store.get_grade(seat_id)
                _print_seat_with_grade(seat_id, name, grade)
                
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                grade = store.get_grade(seat_id)
                _print_seat_with_grade(seat_id, name, grade)
                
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


def _print_seat_with_grade(seat_id, name, grade):
    """[신규 기능] 출력 시 좌석 등급(VIP/Normal)을 명시해 주는 전용 출력 함수"""
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id} [{grade}]: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")