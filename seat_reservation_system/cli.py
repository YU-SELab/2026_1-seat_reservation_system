from seat_reservation_system.seat_store import SeatStore
#구역 정보 추가
from seat_reservation_system.seats import SEAT_IDS, ZONES 

HELP_TEXT = """Commands:
list [zone]               - 전체좌석조회(구역 A/B/C 필터 가능)
reserve <seat_id> <name>  - 좌석 예약
cancel <seat_id> [name]   - 예약취소
status <seat_id>          - 좌석상태 확인
stats [zone]              - 통계조회(구역 A/B/C 필터 가능)
help                      - 도움말 보기
exit                      - 프로그램 종료"""


def run_cli():
    #구역 정보 전달
    store = SeatStore(SEAT_IDS,ZONES) 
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
                zone=args[0].upper() if args else None
                for seat_id, name in store.list_seats(zone):
                    _print_seat(seat_id, name,store.get_zone(seat_id))
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name,zone = store.reserve(int(args[0]), args[1]) #반환값에 zone 추가
                _print_seat(seat_id, name,zone)
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                #zone출력 추
                _print_seat(seat_id, name, store.get_zone(seat_id))
            elif command == "stats":
                zone=args[0].upper() if args else None
                stats = store.stats(zone)
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}".format(
                        **stats
                    )
                )
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name,zone=None):
    label = f"reserved by {name}" if name else "available"
    #구역 정보 없을 경우 생략
    zone_label=f" (Zone {zone})" if zone else ""  
    print(f"Seat {seat_id}{zone_label}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
