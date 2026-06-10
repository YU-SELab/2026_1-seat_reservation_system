from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS


HELP_TEXT = """Commands:
  list - List seats grouped by front/middle/back and left/center/right zones
  reserve <seat_id> <name> - Reserve a seat
  cancel <seat_id> [name] - Cancel a reservation
  status <seat_id> - Show seat status, zone and price
  price <seat_id> - Show seat price
  stats - Show summary stats
  help - Show this help
  exit - Exit the program
"""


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
                _print_seat_layout(store.list_seat_sections())
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                _print_seat_detail(store.seat_detail(seat_id))
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat_detail(store.seat_detail(seat_id))
            elif command == "status":
                _require_args(command, args, 1)
                _print_seat_detail(store.seat_detail(int(args[0])))
            elif command == "price":
                _require_args(command, args, 1)
                detail = store.seat_detail(int(args[0]))
                print(
                    "Seat {seat_id}: Zone {zone_number} {zone}, "
                    "Zone Seat {zone_seat_number}, {price}원".format(**detail)
                )
            elif command == "stats":
                stats = store.stats()
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}, "
                    "Reserved Revenue: {reserved_revenue}원".format(**stats)
                )
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _print_seat_detail(detail):
    label = f"reserved by {detail['name']}" if detail["name"] else "available"
    print(
        "Seat {seat_id}: {label}, Zone {zone_number} {zone}, "
        "Zone Seat {zone_seat_number}, Price: {price}원".format(
            label=label,
            **detail,
        )
    )


def _print_seat_layout(sections):
    print("Seat Layout (number=available, X=reserved)")

    current_row_zone = None
    row_sections = []

    for section in sections:
        if current_row_zone is None:
            current_row_zone = section["row_zone"]

        if section["row_zone"] != current_row_zone:
            _print_row_layout(current_row_zone, row_sections)
            print()
            current_row_zone = section["row_zone"]
            row_sections = []

        row_sections.append(section)

    if row_sections:
        _print_row_layout(current_row_zone, row_sections)


def _print_row_layout(row_zone, row_sections):
    print(f"[{row_zone} 구역]")

    zone_descriptions = []
    seat_groups = []
    for section in row_sections:
        seats = section["seats"]
        start_id = seats[0]["seat_id"]
        end_id = seats[-1]["seat_id"]
        zone_descriptions.append(
            "Zone {zone_number:<2} {column_zone:<2} {start_id:02d}~{end_id:02d}".format(
                zone_number=section["zone_number"],
                column_zone=section["column_zone"],
                start_id=start_id,
                end_id=end_id,
            )
        )
        seat_groups.append(" ".join(_format_seat_token(seat) for seat in seats))

    column_widths = [
        max(_display_width(description), _display_width(seat_group))
        for description, seat_group in zip(zone_descriptions, seat_groups)
    ]

    description_line = " | ".join(
        _pad_display(description, width)
        for description, width in zip(zone_descriptions, column_widths)
    )
    seat_line = " | ".join(
        _pad_display(seat_group, width)
        for seat_group, width in zip(seat_groups, column_widths)
    )

    print("  " + description_line.rstrip())
    print("  " + seat_line.rstrip())


def _display_width(value):
    return sum(2 if ord(char) > 127 else 1 for char in value)


def _pad_display(value, width):
    return value + " " * max(width - _display_width(value), 0)


def _format_seat_token(detail):
    if detail["name"]:
        return "[X]"
    return f"[{detail['seat_id']:02d}]"


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
