from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                    - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
stats                   - Show summary stats
search <name>           - Search seats by name
help                    - Show this help
exit                    - Exit the program"""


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
        if command in ("exit", "quit"):
            break
        if command == "help":
            print(HELP_TEXT)
        elif command == "list":
            for seat_id, name in store.list_seats():
                status = name if name else "available"
                print(f"  Seat {seat_id}: {status}")
        elif command == "reserve":
            if len(args) < 2:
                print("Usage: reserve <seat_id> <name>")
            else:
                try:
                    seat_id, name = store.reserve(int(args[0]), args[1])
                    print(f"  Seat {seat_id} reserved for {name}.")
                except ValueError as e:
                    print(f"  Error: {e}")
        elif command == "cancel":
            if len(args) < 1:
                print("Usage: cancel <seat_id> [name]")
            else:
                try:
                    name = args[1] if len(args) > 1 else None
                    seat_id, _ = store.cancel(int(args[0]), name)
                    print(f"  Seat {seat_id} reservation cancelled.")
                except ValueError as e:
                    print(f"  Error: {e}")
        elif command == "status":
            if len(args) < 1:
                print("Usage: status <seat_id>")
            else:
                try:
                    seat_id, name = store.status(int(args[0]))
                    status = name if name else "available"
                    print(f"  Seat {seat_id}: {status}")
                except ValueError as e:
                    print(f"  Error: {e}")
        elif command == "stats":
            s = store.stats()
            print(f"  Total: {s['total']} | Reserved: {s['reserved']} | Available: {s['available']}")
        elif command == "search":
            if len(args) < 1:
                print("Usage: search <name>")
            else:
                results = store.search_by_name(args[0])
                if results:
                    for seat_id, name in results:
                        print(f"  Seat {seat_id}: {name}")
                else:
                    print(f"  No reservations found for '{args[0]}'.")
        else:
            print(f"  Unknown command: {command}. Type 'help' for available commands.")