from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS
from seat_reservation_system.seats import ZONES

HELP_TEXT = """Commands:
zones                     - List all zones and their seat ranges
list <zone>               - List seats in a specific zone (e.g. list A)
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
                if args:
                    for seat_id, name in store.list_by_zone(args[0]):
                        _print_seat(seat_id, name, zone=args[0].upper())
                else:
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
            elif command == "zones":
                for zone, ids in ZONES.items():
                    print(f"Zone {zone}: seats {ids[0]}~{ids[-1]}")
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name, zone:str = ""):
    label = f"reserved by {name}" if name else "available"
    zone_tag = f"[zone {zone}] " if zone else ""
    print(f"{zone_tag}Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
