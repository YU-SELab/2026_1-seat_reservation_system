from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
search <name>             - Search reservations by name
help                      - Show this help
exit                      - Exit the program"""


def run_cli():
    """사용자 입력을 받아 예약 명령어를 처리하는 메인 루프를 실행합니다."""
    store = SeatStore(SEAT_IDS)
    print("Seat Reservation System CLI")
    print("Type 'help' to see available commands.")
    while True:
        try:
            raw = input("seat> ").strip()
        except EOFError:
            # Ctrl+D 등 EOF가 입력되면 루프를 안전하게 종료합니다.
            print()
            break
        if not raw:
            continue

        parts = raw.split()
        command, args = parts[0].lower(), parts[1:]
        
        # 종료 명령 처리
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
                # 인자가 두 개 이상 주어졌다면 두 번째 인자를 예약자 이름으로 간주합니다.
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
                _require_args(command, args, 1)
                results = store.search(args[0])
                if not results:
                    print(f"No reservations found for '{args[0]}'.")
                else:
                    for seat_id, name in results:
                        _print_seat(seat_id, name)
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            # 예약 실패, 취소 실패 등 예상된 예외 상황에 대한 메시지를 사용자에게 출력합니다.
            print(f"Error: {exc}")


def _print_seat(seat_id, name):
    """좌석 번호와 예약 상태를 사용자 친화적인 텍스트 형식으로 출력합니다."""
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    """명령어 실행에 필요한 최소 인자 개수가 전달되었는지 검증합니다."""
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
