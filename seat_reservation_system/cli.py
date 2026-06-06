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
            # 선택한 좌석의 예약 정보를 바탕으로 텍스트 형태의 예매 확인증을 출력합니다.
            elif command in {"발권"}:
                if not args:
                    print("❌ 사용법: 발권 <좌석번호>")
                    continue
                target_id = args[0]
                found_seat = None
            for seat in store.list_seats():
                if str(seat.id) == target_id:
                    found_seat = seat
                    break
            if not found_seat:
                print("❌ 존재하지 않는 좌석 번호입니다.")
            elif not getattr(found_seat, "is_reserved", False):
                print("❌ 아직 예약되지 않은 빈 좌석은 확인증을 발권할 수 없습니다.")
            else:
                owner = getattr(found_seat, "reserved_by", "기입 없음")
                print("\n==================================")
                print("       🎟️ [좌석 예약 확인증]       ")
                print("==================================")
                print(f" • 좌석 번호: {target_id}번 좌석")
                print(f" • 예 약 자 : {owner} 고객님")
                print(" • 발권 상태: 정상 예약 완료")
                print(" • 이용 안내: 당일 입장 시 제시 요망")
                print("==================================")
                print("※ 본 확인증은 입장권으로 교환이 가능합니다.\n")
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
