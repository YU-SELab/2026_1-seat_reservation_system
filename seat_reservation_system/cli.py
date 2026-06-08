from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                            - List all seats
reserve <zone> <seat_id> <name> - Reserve a seat in a zone
cancel <zone> <seat_id> [name]  - Cancel a reservation
status <zone> <seat_id>         - Show seat status
stats                           - Show summary stats
help                            - Show this help
exit                            - Exit the program"""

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
                for zone, seat_id, name in store.list_seats():
                    _print_seat(zone, seat_id, name)
            elif command == "reserve":
                _require_args(command, args, 3)
                zone = args[0].upper()
                seat_id = int(args[1])
                name = args[2]
                zone, seat_id, name = store.reserve(zone, seat_id, name)
                _print_seat(zone, seat_id, name)
            elif command == "cancel":
                _require_args(command, args, 2)
                zone = args[0].upper()
                seat_id = int(args[1])
                name = args[2] if len(args) > 2 else None
                zone, seat_id, name = store.cancel(zone, seat_id, name)
                _print_seat(zone, seat_id, name)
            elif command == "status":
                _require_args(command, args, 2)
                zone = args[0].upper()
                seat_id = int(args[1])
                zone, seat_id, name = store.status(zone, seat_id)
                _print_seat(zone, seat_id, name)
            elif command == "stats":
                stats = store.stats()
                print("--- Summary Stats ---")
                print(f"Total: {stats['total']}, Reserved: {stats['reserved']}, Available: {stats['available']}")
                if "zones" in stats:
                    print("\n--- Stats by Zone ---")
                    for zone, z_stats in stats["zones"].items():
                        print(f"Zone {zone} -> Total: {z_stats['total']}, Reserved: {z_stats['reserved']}, Available: {z_stats['available']}")
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")

def _print_seat(zone, seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat [{zone}-{seat_id}]: {label}")

def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")