from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

# 현재 좌석 상태를 JSON으로 내보내는 명령어 추가 : export <file_path>
HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
export <file_path>        - Export seat status to a JSON file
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
            # 좌석 상태 내보내기용(JSON) export 명령어 처리 로직 추가
            elif command == "export": 
                # 사용자가 프롬프트에서 export만 입력했을 때의 경고 메세지 노출
                if not args:
                    print("저장할 파일명을 입력해 주세요.")
                    continue

                file_name = args[0]

                # 파일 이름 뒤에 .json 확장자가 없다면 붙여서 반환
                if not file_name.endswith(".json"):
                    file_name = f"{file_name}.json"
                
                # seat_store.py에 정의된 내보내기 함수(export_to_json) 호출
                store.export_to_json(file_name)
                print(f"좌석 상태 내보내기가 완료되었습니다({file_name})")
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
