from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS, SEAT_ROWS, SEATS_PER_ROW

# 인터페이스 한글화
HELP_TEXT = """사용 가능한 명령어:
목록                  - 좌석 목록 조회
예약 <좌석...> <이름>  - 좌석 예약
취소 <좌석...> <이름>  - 예약 취소
상태 <좌석>            - 좌석 상태 확인
통계                   - 예약 통계 조회
도움말                 - 도움말 보기
종료                   - 프로그램 종료"""


def run_cli():
    store = SeatStore(SEAT_IDS)
    print("좌석 예약 시스템")
    print("'도움말'을 입력하면 사용 가능한 명령어를 볼 수 있습니다.")
    while True:
        try:
            raw = input("좌석> ").strip()
        except EOFError:
            print()
            break
        if not raw:
            continue

        parts = raw.split()
        command, args = parts[0].lower(), parts[1:]
        if command == "종료":
            break
        if command == "도움말":
            print(HELP_TEXT)
            continue
        try:
            if command == "목록":
                _print_seat_map(store)
            elif command == "예약":
                # 한번에 여러좌석 예약
                _require_args(command, args, 2)
                seat_ids, name = _parse_reservation_args(args)
                for seat_id, name in store.reserve_many(seat_ids, name):
                    _print_seat(seat_id, name)
            elif command == "취소":
                # 한번에 여러좌석 예약 취소
                _require_args(command, args, 2)
                seat_ids, name = _parse_reservation_args(args)
                for seat_id, name in store.cancel_many(seat_ids, name):
                    _print_seat(seat_id, name)
            elif command == "상태":
                _require_args(command, args, 1)
                seat_id, name = store.status(_normalize_seat_id(args[0]))
                _print_seat(seat_id, name)
            elif command == "통계":
                stats = store.stats()
                print(
                    "전체 좌석: {total}, 예약된 좌석: {reserved}, 예약 가능: {available}".format(
                        **stats
                    )
                )
            else:
                print("알 수 없는 명령어입니다. '도움말'을 입력해 주세요.")
        except ValueError as exc:
            print(f"오류: {exc}")


def _print_seat(seat_id, name):
    label = f"{name}님이 예약한 좌석" if name else "예약 가능"
    print(f"좌석 {seat_id}: {label}")


# 좌석 배치표 정갈하게

def _print_seat_map(store):
    print("스크린")
    print("=" * 31)
    for row in SEAT_ROWS:
        seats = []
        for number in range(1, SEATS_PER_ROW + 1):
            seat_id = f"{row}{number}"
            _, name = store.status(seat_id)
            marker = "X" if name else "O"
            seats.append(f"{seat_id}[{marker}]")
        print("  ".join(seats))
    print("O: 예약 가능, X: 예약된 좌석")


def _parse_reservation_args(args):
    *seat_ids, name = args
    return [_normalize_seat_id(seat_id) for seat_id in seat_ids], name


def _normalize_seat_id(seat_id):
    return seat_id.upper()

# 예약 또는 취소시 좌석 번호와 예약자명 필요
def _require_args(command, args, count):
    if len(args) < count:
        if command in {"예약", "취소"}:
            raise ValueError("예약 또는 예약 취소하기 위해서는 좌석 번호와 예약자 이름이 필요합니다.")
        raise ValueError(f"{command} 명령어에는 {count}개 이상의 값이 필요합니다.")
