from seat_store import SeatStore
from seats import SEAT_IDS

HELP_TEXT = """
┌──────────────────────────────────────────────────────────────┐
│               Seat Reservation System - 명령어               │
├──────────────────────────────────────────────────────────────┤
│  list                          전체 좌석 목록 조회           │
│  hold <seat_id>                좌석 임시 선점 (30초 유지)    │
│  reserve <seat_id> <name>      좌석 예약 (선점 확정 포함)    │
│  wait <seat_id> <name>         예약/선점 좌석 대기열 등록    │
│  queue <seat_id>               특정 좌석 대기열 조회         │
│  cancel <seat_id> [name]       예약/선점 취소                │
│  status <seat_id>              특정 좌석 상태 확인           │
│  stats                         예약 통계 조회                │
│  help                          이 도움말 표시                │
│  exit                          프로그램 종료                 │
└──────────────────────────────────────────────────────────────┘

💡 추가 기능: wait 명령으로 대기열 등록 가능
   취소되거나 hold 가 만료되면 가장 먼저 대기한 사용자가 자동 예약됩니다
"""


def run_cli():
    store = SeatStore(SEAT_IDS)

    print("=" * 64)
    print("            좌석 예약 시스템 (Seat Reservation System)")
    print("=" * 64)
    print("'help' 를 입력하면 사용 가능한 명령어를 볼 수 있습니다.\n")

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
            print("프로그램을 종료합니다.")
            break

        if command == "help":
            print(HELP_TEXT)
            continue

        try:
            if command == "list":
                _cmd_list(store)

            elif command == "hold":
                _require_args(command, args, 1)
                seat_id = store.hold(int(args[0]))
                print(
                    f"좌석 {seat_id} 임시 선점 완료! "
                    f"(30초 내에 'reserve {seat_id} <이름>' 으로 확정하세요)"
                )

            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                print(f"좌석 {seat_id} 예약 완료 — {name}")

            elif command == "wait":
                _require_args(command, args, 2)
                seat_id, position = store.wait(int(args[0]), args[1])
                print(f"좌석 {seat_id} 대기열 등록 완료 — 현재 순번: {position}번")

            elif command == "queue":
                _require_args(command, args, 1)
                _cmd_queue(store, int(args[0]))

            elif command == "cancel":
                _require_args(command, args, 1)
                name_arg = args[1] if len(args) > 1 else None
                seat_id, reassigned_to = store.cancel(int(args[0]), name_arg)
                print(f"좌석 {seat_id} 예약/선점이 취소되었습니다.")
                if reassigned_to:
                    print(f"대기자 '{reassigned_to}'님에게 자동 예약되었습니다.")

            elif command == "status":
                _require_args(command, args, 1)
                seat_id, value, waitlist = store.status(int(args[0]))
                _print_seat(seat_id, value, waitlist)

            elif command == "stats":
                _cmd_stats(store)

            else:
                print("❓ 알 수 없는 명령어입니다. 'help' 를 입력해 주세요.")

        except ValueError as exc:
            print(f"⚠️ 오류: {exc}")


def _cmd_list(store: SeatStore):
    seats = store.list_seats()
    print(f"\n{'번호':>4}  {'상태':<30} {'대기열':>6}")
    print("-" * 48)
    for seat_id, value, wait_count in seats:
        icon, label = _seat_label(value)
        print(f"{seat_id:>4}  {icon} {label:<28} {wait_count:>4}명")
    print()


def _cmd_queue(store: SeatStore, seat_id: int):
    _, queue = store.waitlist(seat_id)
    print(f"\n🪑 좌석 {seat_id} 대기열")
    if not queue:
        print("  - 등록된 대기자가 없습니다.\n")
        return

    for idx, name in enumerate(queue, start=1):
        print(f"  {idx}. {name}")
    print()


def _cmd_stats(store: SeatStore):
    s = store.stats()
    bar_len = 30
    filled = round(bar_len * (s["reserved"] + s["held"]) / max(s["total"], 1))
    bar = "█" * filled + "░" * (bar_len - filled)
    print(
        f"\n📊 통계\n"
        f"  전체: {s['total']}석  |  예약: {s['reserved']}석  "
        f"|  선점: {s['held']}석  |  잔여: {s['available']}석\n"
        f"  대기자 수: {s['waiting']}명\n"
        f"  [{bar}] {filled * 100 // bar_len}% 사용 중\n"
    )


def _print_seat(seat_id: int, value, waitlist: list[str] | None = None):
    icon, label = _seat_label(value)
    print(f"좌석 {seat_id}: {icon} {label}")
    if waitlist is not None:
        if waitlist:
            print(f"대기열: {', '.join(waitlist)}")
        else:
            print("대기열: 없음")


def _seat_label(value) -> tuple[str, str]:
    if value == SeatStore.HOLD_MARKER:
        return "⚠️", "임시 선점 중 (30초 타이머 진행 중)"
    if value:
        return "🔴", f"예약됨 — {value}"
    return "🟢", "예약 가능"


def _require_args(command: str, args: list, count: int):
    if len(args) < count:
        raise ValueError(f"'{command}' 명령어는 인수가 {count}개 필요합니다.")
