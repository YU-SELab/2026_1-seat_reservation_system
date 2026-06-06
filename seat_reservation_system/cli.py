from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS
 
HELP_TEXT = """Commands:
list                           - List all seats
reserve <seat_id> <name>       - Reserve a seat
cancel <seat_id> [name]        - Cancel a reservation
status <seat_id>               - Show seat status
stats                          - Show summary stats
search <name>                  - Search reservations by name
blacklist add <name> [reason]  - Add name to blacklist
blacklist remove <name>        - Remove name from blacklist
blacklist list                 - Show blacklist
help                           - Show this help
exit                           - Exit the program"""
 
 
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
            elif command == "search":
                _require_args(command, args, 1)
                query = " ".join(args)
                results = store.search_by_name(query)
                if not results:
                    print(f"No reservations found for '{query}'.")
                else:
                    print(f"Found {len(results)} result(s) for '{query}':")
                    for seat_id, name in results:
                        _print_seat(seat_id, name)
            elif command == "blacklist":
                _handle_blacklist(store, args)
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")
 
 
def _handle_blacklist(store: SeatStore, args: list) -> None:
    if not args:
        print("Usage: blacklist add <name> [reason] | blacklist remove <name> | blacklist list")
        return
    action = args[0].lower()
    if action == "add":
        if len(args) < 2:
            print("Usage: blacklist add <name> [reason]")
            return
        name = args[1]
        reason = " ".join(args[2:]) if len(args) > 2 else "no reason given"
        store.blacklist_add(name, reason)
        print(f"'{name}' has been added to the blacklist. Reason: {reason}")
    elif action == "remove":
        if len(args) < 2:
            print("Usage: blacklist remove <name>")
            return
        name = args[1]
        store.blacklist_remove(name)
        print(f"'{name}' has been removed from the blacklist.")
    elif action == "list":
        entries = store.blacklist_list()
        if not entries:
            print("Blacklist is empty.")
        else:
            print("Blacklist:")
            for name, reason in entries:
                print(f"  {name}: {reason}")
    else:
        print("Unknown blacklist command. Use add, remove, or list.")
 
 
def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")
 
 
def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")