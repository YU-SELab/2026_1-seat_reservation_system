from seat_reservation_system.seat_store import SeatStore
# get_seat_info 함수를 추가로 가져옵니다.
from seat_reservation_system.seats import SEAT_IDS, get_seat_info

HELP_TEXT = """Commands:
list                      - List all seats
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
                for seat_id, name in store.list_seats():
                    _print_seat(seat_id, name)
            elif command == "reserve":
                _require_args(command, args, 2)
                # 좌석 번호가 숫자인지 검사
                if not args[0].isdigit():
                    raise ValueError("좌석 번호는 올바른 숫자여야 합니다.")
                seat_id, name = store.reserve(int(args[0]), args[1])
                _print_seat(seat_id, name)
            elif command == "cancel":
                _require_args(command, args, 1)
                # 좌석 번호가 숫자인지 검사
                if not args[0].isdigit():
                    raise ValueError("좌석 번호는 올바른 숫자여야 합니다.")
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
            elif command == "status":
                _require_args(command, args, 1)
                # 좌석 번호가 숫자인지 검사
                if not args[0].isdigit():
                    raise ValueError("좌석 번호는 올바른 숫자여야 합니다.")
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
                
        # 발생한 에러를 가로채서 명확한 한국어 메시지로 변경하여 출력
        except ValueError as exc:
            err_msg = str(exc)
            if "requires" in err_msg:
                print(f"입력 오류: {err_msg}")
            elif "does not exist" in err_msg:
                print("입력 오류: 존재하지 않는 좌석 번호입니다. (1~20 사이의 숫자를 입력해 주세요)")
            elif "already reserved" in err_msg:
                print("입력 오류: 이미 예약된 좌석입니다.")
            elif "is not reserved" in err_msg:
                print("입력 오류: 현재 예약되어 있지 않은 좌석입니다.")
            elif "does not match" in err_msg:
                print("입력 오류: 예약자 이름이 일치하지 않습니다.")
            else:
                print(f"오류: {err_msg}")


def _print_seat(seat_id, name):
    # 좌석 등급과 가격 정보를 가져옴
    grade, price = get_seat_info(seat_id)
    
    if name:
        label = f"reserved by {name} [{grade}석 - 결제금액: {price:,}원]"
    else:
        label = f"available [{grade}석 - 가격: {price:,}원]"
        
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")