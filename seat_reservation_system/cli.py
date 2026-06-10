from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
areas                     - Show available seat areas
area <area_name>          - List seats in an area (example: area A)
recommend <area_name>     - Recommend an available seat in an area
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
    print("Type 'areas' to see available seat areas.")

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

            elif command == "areas":
                _print_areas(store)

            elif command == "area":
                if not args:
                    _print_areas(store)
                    print("Use 'area <area_name>' to list seats in a specific area.")
                    continue

                area_name = args[0]
                print(f"Area {area_name.upper()} seats:")
                for seat_id, name in store.list_area_seats(area_name):
                    _print_seat(seat_id, name)

            elif command == "recommend":
                _require_args(command, args, 1)
                area_name = args[0]
                seat_id = store.recommend_seat(area_name)
                print(f"Recommended seat in Area {area_name.upper()}: Seat {seat_id}")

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

            else:
                print("Unknown command. Type 'help' for commands.")

        except ValueError as exc:
            print(f"Error: {exc}")


def _print_areas(store):
    print("Available areas:")

    for area in store.list_areas():
        print(
            "Area {name}: Seat {start} ~ {end}, Available {available}/{total}".format(
                **area
            )
        )


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")