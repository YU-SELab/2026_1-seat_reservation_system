from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
reserve_multi <name> <id1> <id2>.. - Reserve multiple seats
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats
search <name>             - Search seats by reservation name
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
            elif command == "reserve_multi":
                # 이름과 최소 1개 이상의 좌석 번호가 필요하므로 인자가 최소 2개 이상인지 확인
                _require_args(command, args, 2)
                name = args[0]
                # args[1:]에 들어있는 나머지 좌석 번호들을 숫자로 변환
                seat_ids = [int(sid) for sid in args[1:]]
                
                # store에서 동시 예약 처리 후 예약된 좌석 목록과 이름을 받아옴
                reserved_ids, res_name = store.reserve_multiple(seat_ids, name)
                
                # 예약된 좌석들을 한 줄씩 화면에 출력
                for seat_id in reserved_ids:
                    _print_seat(seat_id, res_name)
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
            elif command == "search":
                _require_args(command, args, 1)  # 이름 인자가 들어왔는지 확인
                target_name = args[0]
                
                # seat_store에서 구현한 검색 기능 호출
                seat_ids = store.search_by_name(target_name)
                
                # 검색 결과 출력
                if not seat_ids:
                    print(f"No reservations found for '{target_name}'.")
                else:
                    seats_str = ", ".join(map(str, seat_ids))
                    print(f"Name '{target_name}' is reserved at Seat {seats_str}.")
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
