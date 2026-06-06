from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
layout                    - Show seat layout visualization
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
help                      - Show this help
exit                      - Exit the program"""


def show_seat_layout(seat_store):
    print("\n===== 🎬 좌석 배치도 =====")
    print("  [스크린 방향]")
    print("------------------------")
    
    # 한 줄에 배치할 좌석 수
    seats_per_row = 5
    
    # 딕셔너리의 키(seat_id)를 기준으로 오름차순 정렬된 리스트를 만듭니다.
    all_seats = sorted(seat_store._seats.items(), key=lambda x: x[0])
    
    # 정렬된 좌석들을 seats_per_row(5개)씩 쪼개서 출력합니다.
    for i in range(0, len(all_seats), seats_per_row):
        row_seats = all_seats[i:i + seats_per_row]
        row_str = []
        
        for seat_id, name in row_seats:
            if name:
                row_str.append("[\033[91m X \033[0m]")  # 터미널에서 X를 빨간색으로 표시
            else:
                row_str.append(f"[{seat_id:02d}]")       # 빈 자리는 [01], [02] 형태로 표시
                
        # 행 번호 계산 (1부터 시작)
        row_num = (i // seats_per_row) + 1
        print(f"Row {row_num} : " + " ".join(row_str))
        
    print("------------------------")
    print("💡 [숫자]: 예약 가능 | [ X ]: 예약 완료\n")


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
            # layout 명령어 분기 처리
            if command == "layout":
                show_seat_layout(store)
            elif command == "list":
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