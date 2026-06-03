from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id>          - Cancel a reservation (requires password)
status <seat_id>          - Show seat status
stats                     - Show summary stats
help                      - Show this help
exit                      - Exit the program"""

def run_cli():
    store = SeatStore(SEAT_IDS)
    print("=== 좌석 예약 시스템 ===")
    print("도움말을 보려면 'help'를 입력하세요.")
    
    while True:
        try:
            raw = input("\nseat> ").strip()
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
            # 좌석 번호에서 <, > 기호 자동 제거 처리
            def get_seat_id(arg):
                return int(arg.replace('<', '').replace('>', ''))

            if command == "list":
                for seat_id, name in store.list_seats():
                    _print_seat(seat_id, name)

            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id = get_seat_id(args[0])
                name = args[1]
                
                # 비밀번호 재입력 루프
                while True:
                    password = input("예약용 비밀번호를 입력하세요: ")
                    try:
                        store.reserve(seat_id, name, password)
                        print(f"좌석 {seat_id} 예약 완료!")
                        break
                    except ValueError as e:
                        print(f"오류: {e}")
                        if input("다시 시도하시겠습니까? (y/n): ").lower() != 'y': break

            elif command == "cancel":
                _require_args(command, args, 1)
                seat_id = get_seat_id(args[0])
                
                # 취소 시 비밀번호 검증
                password = input("취소를 위해 비밀번호를 입력하세요: ")
                store.cancel(seat_id, password)
                print(f"좌석 {seat_id} 취소되었습니다.")

            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(get_seat_id(args[0]))
                _print_seat(seat_id, name)

            elif command == "stats":
                stats = store.stats()
                print("Total: {total}, Reserved: {reserved}, Available: {available}".format(**stats))
            
            else:
                print("알 수 없는 명령어입니다. 'help'를 입력하세요.")
        except ValueError as exc:
            print(f"Error: {exc}")

def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")

def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"'{command}' 명령어는 {count}개의 인자가 필요합니다.")