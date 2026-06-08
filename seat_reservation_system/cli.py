from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                      - List all seats
reserve <seat_id> <name>  - Reserve a seat
cancel <seat_id> [name]   - Cancel a reservation
status <seat_id>          - Show seat status
wait <seat_id> <name>     - Join waiting list
waiting <seat_id>         - Show waiting list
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

                seat_id, name = store.reserve(
                    int(args[0]),
                    args[1]
                )

                _print_seat(seat_id, name)

            elif command == "cancel":
                _require_args(command, args, 1)

                name = args[1] if len(args) > 1 else None

                seat_id, name = store.cancel(
                    int(args[0]),
                    name
                )

                _print_seat(seat_id, name)

            elif command == "status":
                _require_args(command, args, 1)

                seat_id, name = store.status(
                    int(args[0])
                )

                _print_seat(seat_id, name)

            elif command == "wait":
                _require_args(command, args, 2)

                store.join_waiting_list(
                    int(args[0]),
                    args[1]
                )

                print("Added to waiting list.")

            elif command == "waiting":
                _require_args(command, args, 1)

                waiting = store.get_waiting_list(
                    int(args[0])
                )

                if not waiting:
                    print("No waiting users.")
                else:
                    print("Waiting List:")
                    for idx, user in enumerate(waiting, start=1):
                        print(f"{idx}. {user}")

            elif command == "stats":
                stats = store.stats()
                _print_stats(stats)

            else:
                print(
                    "Unknown command. Type 'help' for commands."
                )

        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _print_stats(stats):
    reserved_list = _format_seat_list(
        stats["reserved_seats"]
    )

    available_list = _format_seat_list(
        stats["available_seats"]
    )

    bar = _make_occupancy_bar(
        stats["occupancy_rate"]
    )

    print(f"Total seats     : {stats['total']}")
    print(f"Reserved seats  : {stats['reserved']}")
    print(f"Available seats : {stats['available']}")
    print(
        f"Occupancy rate  : "
        f"{stats['occupancy_rate']:.1f}%"
    )
    print(
        f"Availability    : "
        f"{stats['availability_rate']:.1f}%"
    )
    print(f"Reserved list   : {reserved_list}")
    print(f"Available list  : {available_list}")
    print(
        f"Occupancy bar   : "
        f"{bar} {stats['occupancy_rate']:.1f}%"
    )
    print(f"Status          : {stats['status']}")


def _format_seat_list(seat_ids):
    if not seat_ids:
        return "-"

    return ", ".join(
        str(seat_id)
        for seat_id in seat_ids
    )


def _make_occupancy_bar(
    occupancy_rate,
    width=20
):
    filled = round(
        width * occupancy_rate / 100
    )

    empty = width - filled

    return "[" + "#" * filled + "-" * empty + "]"


def _require_args(
    command,
    args,
    count
):
    if len(args) < count:
        raise ValueError(
            f"Usage: {command} "
            f"requires {count} argument(s)."
        )