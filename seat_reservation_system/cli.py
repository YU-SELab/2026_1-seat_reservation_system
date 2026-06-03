from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS, SEAT_ZONES

HELP_TEXT = """Commands:
list [zone]               - List all seats, or seats in a zone (A/B/C)
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                     - Show summary stats (overall and per zone)
help                      - Show this help
exit                      - Exit the program"""


def run_cli():
    store = SeatStore(SEAT_IDS, zones=SEAT_ZONES)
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
                # 구역 인자가 있으면 대문자로 통일해서 필터링 (예: list a -> A구역)
                zone = args[0].upper() if args else None
                for seat_id, name in store.list_seats(zone):
                    _print_seat(seat_id, name, store.zone_of(seat_id))
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                _print_seat(seat_id, name, store.zone_of(seat_id))
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name, store.zone_of(seat_id))
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                _print_seat(seat_id, name, store.zone_of(seat_id))
            elif command == "stats":
                stats = store.stats()
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}".format(
                        **stats
                    )
                )
                # 전체 통계 아래에 구역별 통계를 구역 이름순으로 출력
                for zone, zone_stats in sorted(store.zone_stats().items()):
                    print(
                        "Zone {zone} - Total: {total}, Reserved: {reserved}, "
                        "Available: {available}".format(zone=zone, **zone_stats)
                    )
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name, zone=None):
    # 구역이 있으면 "Seat 3 [A]: ..." 형식으로 구역을 함께 표시
    label = f"reserved by {name}" if name else "available"
    seat = f"Seat {seat_id} [{zone}]" if zone else f"Seat {seat_id}"
    print(f"{seat}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
