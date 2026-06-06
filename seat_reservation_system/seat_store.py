import threading


class SeatStore:
    """
    인메모리 좌석 관리 저장소

    - None       : 예약 가능
    - "__HOLD__" : 임시 선점 (hold)
    - str        : 예약자 이름

    추가 기능:
    - waitlist   : 예약/선점 중인 좌석에 대한 대기열 관리
      취소 또는 hold 만료 시, 가장 먼저 대기한 사용자가 자동 예약됩니다
    """

    HOLD_MARKER = "__HOLD__"

    def __init__(self, seat_ids, hold_duration: int = 30):
        self._seats: dict[int, str | None] = {sid: None for sid in seat_ids}
        self._timers: dict[int, threading.Timer] = {}
        self._waitlists: dict[int, list[str]] = {sid: [] for sid in seat_ids}
        self._lock = threading.Lock()
        self.hold_duration = hold_duration

    def list_seats(self):
        """모든 좌석의 (seat_id, value, wait_count) 목록을 반환합니다."""
        with self._lock:
            return [
                (seat_id, value, len(self._waitlists[seat_id]))
                for seat_id, value in self._seats.items()
            ]

    def hold(self, seat_id: int, duration: int | None = None) -> int:
        """좌석을 임시 선점합니다."""
        if duration is None:
            duration = self.hold_duration

        with self._lock:
            current = self._get_unsafe(seat_id)
            if current == self.HOLD_MARKER:
                raise ValueError(f"좌석 {seat_id}은(는) 이미 다른 사람이 임시 선점 중입니다.")
            if current is not None:
                raise ValueError(f"좌석 {seat_id}은(는) 이미 예약되어 있습니다.")

            self._seats[seat_id] = self.HOLD_MARKER
            self._set_timer(seat_id, duration)

        return seat_id

    def reserve(self, seat_id: int, name: str) -> tuple[int, str]:
        """좌석을 예약합니다."""
        clean_name = self._validate_name(name)

        with self._lock:
            current = self._get_unsafe(seat_id)
            if current is not None and current != self.HOLD_MARKER:
                raise ValueError(f"좌석 {seat_id}은(는) 이미 '{current}'님이 예약하였습니다.")

            self._cancel_timer_unsafe(seat_id)
            self._seats[seat_id] = clean_name
            self._remove_from_waitlist_unsafe(seat_id, clean_name)

        return seat_id, clean_name

    def cancel(self, seat_id: int, name: str | None = None) -> tuple[int, str | None]:
        """
        예약 또는 임시 선점을 취소합니다.

        - name 을 전달하면 예약자 이름이 일치해야만 취소됩니다
        - 대기열이 있으면 다음 사용자가 자동 예약됩니다
        """
        with self._lock:
            current = self._get_unsafe(seat_id)
            if current is None:
                raise ValueError(f"좌석 {seat_id}은(는) 예약/선점 상태가 아닙니다.")

            if current != self.HOLD_MARKER and name and current != name.strip():
                raise ValueError(
                    f"입력한 이름 '{name}'이(가) 예약자 '{current}'와 다릅니다."
                )

            self._cancel_timer_unsafe(seat_id)
            reassigned_to = self._release_and_assign_waitlist_unsafe(seat_id)

        return seat_id, reassigned_to

    def wait(self, seat_id: int, name: str) -> tuple[int, int]:
        """예약/선점 중인 좌석의 대기열에 사용자를 추가합니다."""
        clean_name = self._validate_name(name)

        with self._lock:
            current = self._get_unsafe(seat_id)
            if current is None:
                raise ValueError(
                    f"좌석 {seat_id}은(는) 현재 비어 있습니다. "
                    f"'reserve {seat_id} {clean_name}' 명령으로 바로 예약해 주세요."
                )
            if current == clean_name:
                raise ValueError(f"'{clean_name}'님은 이미 좌석 {seat_id}을(를) 예약 중입니다.")
            if clean_name in self._waitlists[seat_id]:
                raise ValueError(f"'{clean_name}'님은 이미 좌석 {seat_id} 대기열에 등록되어 있습니다.")

            self._waitlists[seat_id].append(clean_name)
            return seat_id, len(self._waitlists[seat_id])

    def waitlist(self, seat_id: int) -> tuple[int, list[str]]:
        """특정 좌석의 대기열을 반환합니다."""
        with self._lock:
            self._get_unsafe(seat_id)
            return seat_id, list(self._waitlists[seat_id])

    def status(self, seat_id: int) -> tuple[int, str | None, list[str]]:
        """특정 좌석의 상태와 대기열을 반환합니다."""
        with self._lock:
            return seat_id, self._get_unsafe(seat_id), list(self._waitlists[seat_id])

    def stats(self) -> dict:
        """전체 예약 통계를 반환합니다."""
        with self._lock:
            reserved = sum(
                1 for v in self._seats.values() if v and v != self.HOLD_MARKER
            )
            held = sum(1 for v in self._seats.values() if v == self.HOLD_MARKER)
            waiting = sum(len(q) for q in self._waitlists.values())
            total = len(self._seats)

        return {
            "total": total,
            "reserved": reserved,
            "held": held,
            "available": total - reserved - held,
            "waiting": waiting,
        }

    def _validate_name(self, name: str) -> str:
        if not name or not name.strip():
            raise ValueError("예약자 이름을 입력해 주세요.")
        return name.strip()

    def _get_unsafe(self, seat_id: int) -> str | None:
        if seat_id not in self._seats:
            raise ValueError(f"존재하지 않는 좌석 번호입니다: {seat_id}")
        return self._seats[seat_id]

    def _set_timer(self, seat_id: int, duration: int) -> None:
        self._cancel_timer_unsafe(seat_id)
        timer = threading.Timer(duration, self._expire_hold, args=[seat_id])
        timer.daemon = True
        self._timers[seat_id] = timer
        timer.start()

    def _cancel_timer_unsafe(self, seat_id: int) -> None:
        timer = self._timers.pop(seat_id, None)
        if timer:
            timer.cancel()

    def _remove_from_waitlist_unsafe(self, seat_id: int, name: str) -> None:
        queue = self._waitlists[seat_id]
        try:
            queue.remove(name)
        except ValueError:
            pass

    def _release_and_assign_waitlist_unsafe(self, seat_id: int) -> str | None:
        self._seats[seat_id] = None
        if self._waitlists[seat_id]:
            next_name = self._waitlists[seat_id].pop(0)
            self._seats[seat_id] = next_name
            return next_name
        return None

    def _expire_hold(self, seat_id: int) -> None:
        with self._lock:
            if self._seats.get(seat_id) != self.HOLD_MARKER:
                return

            reassigned_to = self._release_and_assign_waitlist_unsafe(seat_id)
            self._timers.pop(seat_id, None)

        print(
            f"\n[⏰ EXPIRED] 좌석 {seat_id} 임시 선점이 만료되었습니다.",
            flush=True,
        )
        if reassigned_to:
            print(
                f"[🎟️ WAITLIST] 좌석 {seat_id}이 대기자 '{reassigned_to}'님에게 자동 예약되었습니다.",
                flush=True,
            )
        else:
            print(
                f"[🟢 AVAILABLE] 좌석 {seat_id}이 다시 예약 가능 상태가 되었습니다.",
                flush=True,
            )
        print("seat> ", end="", flush=True)
