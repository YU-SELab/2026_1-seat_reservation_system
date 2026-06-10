from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
search <name>             - Search seats by reservation name
help                      - Show this help
exit                      - Exit the program"""


def run_cli():
    """CLI 메인 루프를 실행하여 사용자 입력을 받고 알맞은 비즈니스 로직 함수로 분기합니다."""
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
            elif command == "search":
                # 이름으로 검색하기 위한 인자 개수 검증 (이름 1개 필수)
                _require_args(command, args, 1)
                search_name = args[0]
                results = store.search_by_name(search_name)
                
                # 검색 결과가 없을 때와 있을 때의 처리 분기
                if not results:
                    print(f"No reservations found for name: {search_name}")
                else:
                    for seat_id, name in results:
                        _print_seat(seat_id, name)
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name):
    """좌석 출력 형식을 통일하여 화면에 포맷팅된 문자열을 출력합니다."""
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    """명령어 수행에 필요한 최소 인자 개수가 충족되었는지 검증합니다."""
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")