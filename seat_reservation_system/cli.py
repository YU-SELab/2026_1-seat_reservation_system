from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

# 구역(Zone) 개념이 추가된 도움말 텍스트
HELP_TEXT = """Commands:
list                                   - List all seats by zone
reserve <zone> <seat_id> <name>        - Reserve a seat (e.g., reserve A 10 Tom)
cancel <zone> <seat_id> [name]         - Cancel a reservation
status <zone> <seat_id>                - Show seat status
stats                                  - Show summary stats
help                                   - Show this help
exit                                   - Exit the program"""


def run_cli():
    store = SeatStore(SEAT_IDS)
    print("Seat Reservation System CLI (with Zones)")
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
                # store.list_seats()가 (zone, seat_id, name)을 반환한다고 가정
                for zone, seat_id, name in store.list_seats():
                    _print_seat(zone, seat_id, name)
                    
            elif command == "reserve":
                # 인자 개수 변경: <zone> <seat_id> <name> -> 총 3개 필요
                _require_args(command, args, 3)
                zone = args[0].upper()          # 구역 (대문자 통일)
                seat_id = int(args[1])          # 좌석 번호
                name = args[2]                  # 예약자 이름
                
                zone, seat_id, name = store.reserve(zone, seat_id, name)
                _print_seat(zone, seat_id, name)
                
            elif command == "cancel":
                # 인자 개수 변경: <zone> <seat_id> [name] -> 최소 2개 필요
                _require_args(command, args, 2)
                zone = args[0].upper()
                seat_id = int(args[1])
                name = args[2] if len(args) > 2 else None
                
                zone, seat_id, name = store.cancel(zone, seat_id, name)
                _print_seat(zone, seat_id, name)
                
            elif command == "status":
                # 인자 개수 변경: <zone> <seat_id> -> 총 2개 필요
                _require_args(command, args, 2)
                zone = args[0].upper()
                seat_id = int(args[1])
                
                zone, seat_id, name = store.status(zone, seat_id)
                _print_seat(zone, seat_id, name)
                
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


def _print_seat(zone, seat_id, name):
    """구역 정보를 포함하여 출력하도록 수정"""
    label = f"reserved by {name}" if name else "available"
    print(f"Seat [{zone}] {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        # 명령어별로 정확한 가이드를 제공하도록 예시 추가
        usage_map = {
            "reserve": "reserve <zone> <seat_id> <name>",
            "cancel": "cancel <zone> <seat_id> [name]",
            "status": "status <zone> <seat_id>"
        }
        usage = usage_map.get(command, f"{command} requires {count} argument(s).")
        raise ValueError(f"Usage: {usage}")