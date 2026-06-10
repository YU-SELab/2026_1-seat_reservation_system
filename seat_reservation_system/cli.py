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
reserve <seat_id> <name> [--youth]       - 정식 예약 (청년 할인)
hold <seat_id> <name> [minutes]          - 임시 예약 (기본 5분 선점)
confirm <seat_id> [--youth]              - 임시 예약을 정식 예약으로 전환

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
            elif command == "hold":
            # 사용자가 입력한 분(minutes)만큼 store.hold() 실행
            elif command == "confirm":
            # 임시 예약된 좌석을 store.confirm_hold()로 확정
           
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
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, info):
    if info is None:
        # 1. 빈 좌석인 경우
        label = "Available"
    elif info.get("is_hold"):
        # 2. 임시 예약(Hold) 상태인 경우 -> HELD와 만료시간 표시
        # expires_at이 datetime 객체이므로 시:분:초 형식으로 출력
        expire_str = info["expires_at"].strftime('%H:%M:%S')
        label = f"HELD (Expires: {expire_str})"
    else:
        # 3. 정식 예약 상태인 경우 -> 청년 할인 여부에 따라 뒤에 [Youth] 추가
        discount_label = " [Youth]" if info.get("is_youth") else ""
        label = f"Reserved by {info['name']}{discount_label}"
        
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
