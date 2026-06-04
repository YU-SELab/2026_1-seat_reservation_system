from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                        - List all seats
reserve <seat_ids...> <name>- Reserve one or multiple seats (e.g., reserve 3 4 5 Alex)
cancel <seat_id> [name]     - Cancel a reservation
status <seat_id | name>     - Show seat status by ID or search by name
stats                       - Show summary stats
help                        - Show this help
exit                        - Exit the program"""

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
                
                seat_ids = []
                name_parts = []
                
                for arg in args:
                    clean_arg = arg.rstrip(',')
                    
                    if clean_arg.isdigit():
                        seat_ids.append(int(clean_arg))
                    else:
                        if any(char.isdigit() for char in arg):
                            raise ValueError("Name cannot contain numbers.")
                        name_parts.append(arg)
                
                if not seat_ids:
                    raise ValueError("No seat IDs provided.")
                if not name_parts:
                    raise ValueError("No name provided.")
                    
                name = " ".join(name_parts)
                
                reserved_seats, name = store.reserve_multiple(seat_ids, name)
                for sid in reserved_seats:
                    _print_seat(sid, name)
                    
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
                
            elif command == "status":
                _require_args(command, args, 1)
                
                # 입력값이 숫자이면 -> 기존의 좌석 번호 조회
                if len(args) == 1 and args[0].isdigit():
                    seat_id, name = store.status(int(args[0]))
                    _print_seat(seat_id, name)
                
                # 숫자가 아니거나 띄어쓰기가 있으면 -> 이름으로 검색
                else:
                    search_name = " ".join(args)
                    found_seats = store.find_by_name(search_name)
                    
                    if not found_seats:
                        print(f"No reservations found for '{search_name}'.")
                    else:
                        print(f"--- Search results for '{search_name}' ---")
                        for seat_id, name in found_seats:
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
        raise ValueError(f"Usage: {command} requires at least {count} argument(s).")