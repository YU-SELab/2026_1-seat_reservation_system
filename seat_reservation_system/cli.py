from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

#한 번에 여러 좌석을 예약/취소하는 명령어 추가
HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
reserve_multi <name> <seat_id> - Reserve multiple seats (e.g., reserve_multi Alice 1 2 3)
cancel <seat_id> [name]   - Cancel a reservation
cancel_multi <seat_id> [name]ghrtl  - Cancel multiple seats (e.g., cancel_multi 1 2 3)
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
            #좌석 여러개를 한 번에 예약하는 명령어
            elif command == "reserve_multi":
                _require_args(command, args, 2)
                name = args[0]      #인자 1: 예약자 이름
                seat_ids = args[1:]     #나머지 인자: 좌석 ID 배열
                for s_id in seat_ids:
                    try:
                        #변환 중 예외 처리나 예약 실패 처리를 개별적으로 진행
                        seat_id, reserved_name = store.reserve(int(s_id), name)
                        _print_seat(seat_id, reserved_name)
                    except ValueError as exc:
                        print(f"Seat {s_id} Error: {exc}")
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
            #좌석 여러개를 한 번에 취소하는 명령어
            elif command == "cancel_multi":
                _require_args(command, args, 2)
                name = args[0]      #인자 1: 취소 요청자 이름
                seat_ids = args[1:]     #나머지 인자: 좌석 ID 배열
                for s_id in seat_ids:
                    try:
                        #seat_id와 검증할 name을 넘겨줌
                        seat_id, canceled_name = store.cancel(int(s_id), name)
                        _print_seat(seat_id, canceled_name)
                    except ValueError as exc:
                        print(f"Seat {s_id} Error: {exc}")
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
