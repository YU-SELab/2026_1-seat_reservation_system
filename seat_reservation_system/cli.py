from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

COLS = 5

HELP_TEXT = """
┌─────────────────────────────────────────────────────┐
│                     명령어 목록                      │
├──────────────────────────┬──────────────────────────┤
│  list                    │  전체 좌석 현황 보기      │
│  reserve <번호> <이름>   │  좌석 예약                │
│  cancel <번호> [이름]    │  예약 취소                │
│  status <번호>           │  특정 좌석 상태 확인      │
│  stats                   │  예약 통계 보기           │
│  help                    │  이 도움말 보기           │
│  exit                    │  종료                     │
└──────────────────────────┴──────────────────────────┘
"""


def _print_seat_grid(store):
    seats = dict(store.list_seats())
    rows = [list(seats.items())[i:i + COLS] for i in range(0, len(seats), COLS)]

    print("\n  좌석 현황  ( O = 예약가능 / X = 예약중 )\n")
    print("  " + "─" * (COLS * 10 + 1))
    for row in rows:
        ids_line = "  │"
        status_line = "  │"
        for seat_id, name in row:
            ids_line += f"  {seat_id:>2}번   │"
            mark = " X " if name else " O "
            status_line += f"   {mark}   │"
        print(ids_line)
        print(status_line)
        print("  " + "─" * (COLS * 10 + 1))
    print()


def _print_seat(seat_id, name):
    if name:
        print(f"  [ {seat_id}번 ] 예약중  →  {name}")
    else:
        print(f"  [ {seat_id}번 ] 예약가능")


def _print_stats(stats):
    total = stats["total"]
    reserved = stats["reserved"]
    available = stats["available"]
    bar_len = 20
    filled = round(bar_len * reserved / total) if total else 0
    bar = "█" * filled + "░" * (bar_len - filled)
    print(f"\n  전체: {total}석  │  예약: {reserved}석  │  남은 자리: {available}석")
    print(f"  [{bar}]  {reserved}/{total}\n")


def run_cli():
    store = SeatStore(SEAT_IDS)
    print("\n========================================")
    print("      자리 예매 시스템에 오신 걸 환영합니다!")
    print("========================================")
    print(HELP_TEXT)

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
            print("\n  프로그램을 종료합니다. 안녕히 가세요!\n")
            break
        if command == "help":
            print(HELP_TEXT)
            continue
        try:
            if command == "list":
                _print_seat_grid(store)
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                print(f"\n  예약 완료!")
                _print_seat(seat_id, name)
                print()
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, _ = store.cancel(int(args[0]), name)
                print(f"\n  예약이 취소되었습니다.")
                _print_seat(seat_id, None)
                print()
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                print()
                _print_seat(seat_id, name)
                print()
            elif command == "stats":
                _print_stats(store.stats())
            else:
                print("  알 수 없는 명령어입니다. 'help' 를 입력해 보세요.")
        except ValueError as exc:
            print(f"  오류: {exc}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"'{command}' 명령어는 인수가 {count}개 필요합니다.")
