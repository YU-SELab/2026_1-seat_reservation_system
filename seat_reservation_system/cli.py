from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                               - List all seats
reserve <seat_id> <name> [연령]    - Reserve a seat (연령: 성인/청소년/경로)
cancel <seat_id> [name]            - Cancel a reservation
status <seat_id>                   - Show seat status
stats                              - Show summary stats
help                               - Show this help
exit                               - Exit the program"""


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
                # 3번째 인자(연령대)가 입력되지 않으면 기본값 '성인' 적용
                age_type = args[2] if len(args) > 2 else "성인"
                seat_id, data = store.reserve(int(args[0]), args[1], age_type)
                _print_seat(seat_id, data)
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
                # 통계 출력에 총매출액 추가
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}, Revenue: {revenue}원".format(
                        **stats
                    )
                )
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, data):
    # data가 단순 문자열이 아니라 딕셔너리로 들어옴
    if data is None:
        label = "available"
    else:
        label = f"reserved by {data['name']} ({data['age_type']} - {data['price']}원)"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
