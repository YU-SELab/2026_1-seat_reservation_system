import time
from collections import deque


class SeatStore:
    """좌석 예약 + 취소표 대기 알림 기능.

    - 좌석 상태:
        None                          : 비어 있음
        ("reserved", name)            : 예약됨
        ("hold", name, expires_at)    : 대기자에게 우선 예약 보류 중
    - 대기열: seat_id -> deque([name, ...])
    """

    HOLD_SECONDS = 60  # 알림 후 우선 예약 유효 시간(초)

    def __init__(self, seat_ids, notifier=None):
        self._seats = {sid: None for sid in seat_ids}
        self._waitlist = {sid: deque() for sid in seat_ids}
        self._notifier = notifier

    # ---------- 내부 유틸 ----------
    def _check_seat(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")

    def _expire_hold_if_needed(self, seat_id):
        state = self._seats[seat_id]
        if isinstance(state, tuple) and state[0] == "hold":
            _, holder, expires_at = state
            if time.time() >= expires_at:
                # 보류 만료 → 좌석을 비우고 다음 대기자에게 알림
                self._seats[seat_id] = None
                if self._notifier:
                    self._notifier.push(
                        holder,
                        f"좌석 {seat_id} 우선 예약 시간이 만료되었습니다.",
                    )
                self._promote_next_waiter(seat_id)

    def _promote_next_waiter(self, seat_id):
        """대기열 맨 앞 사용자를 hold 상태로 전환하고 알림 발송."""
        if self._seats[seat_id] is not None:
            return
        if not self._waitlist[seat_id]:
            return
        next_user = self._waitlist[seat_id].popleft()
        expires_at = time.time() + self.HOLD_SECONDS
        self._seats[seat_id] = ("hold", next_user, expires_at)
        if self._notifier:
            self._notifier.push(
                next_user,
                f"좌석 {seat_id} 취소표 발생! {self.HOLD_SECONDS}초 안에 "
                f"'reserve {seat_id} {next_user}' 명령으로 예약하세요.",
            )

    def _holder_name(self, state):
        if state is None:
            return None
        return state[1]  # ("reserved", name) 또는 ("hold", name, ...)

    # ---------- 공개 API ----------
    def list_seats(self):
        result = []
        for sid in self._seats:
            self._expire_hold_if_needed(sid)
            state = self._seats[sid]
            if state is None:
                label = None
            elif state[0] == "reserved":
                label = f"reserved by {state[1]}"
            else:
                remain = max(0, int(state[2] - time.time()))
                label = f"on hold for {state[1]} ({remain}s left)"
            wait_n = len(self._waitlist[sid])
            if wait_n:
                label = (label or "available") + f" | waiting: {wait_n}"
            result.append((sid, label))
        return result

    def reserve(self, seat_id, name):
        self._check_seat(seat_id)
        self._expire_hold_if_needed(seat_id)
        state = self._seats[seat_id]

        if state is None:
            self._seats[seat_id] = ("reserved", name)
            return seat_id, name

        if state[0] == "hold":
            if state[1] != name:
                raise ValueError(
                    f"Seat is on hold for {state[1]}. Cannot reserve."
                )
            # 알림 받은 본인이 우선 예약 확정
            self._seats[seat_id] = ("reserved", name)
            return seat_id, name

        # 이미 예약된 좌석
        raise ValueError(
            f"Seat is already reserved by {state[1]}. "
            f"Use 'wait {seat_id} {name}' to join waitlist."
        )

    def cancel(self, seat_id, name=None):
        self._check_seat(seat_id)
        state = self._seats[seat_id]
        if state is None:
            raise ValueError("Seat is not reserved.")
        current = state[1]
        if name and current != name:
            raise ValueError("Name does not match the reservation.")

        self._seats[seat_id] = None
        # 대기자에게 알림 + 우선 예약권 부여
        self._promote_next_waiter(seat_id)
        return seat_id, None

    def status(self, seat_id):
        self._check_seat(seat_id)
        self._expire_hold_if_needed(seat_id)
        return seat_id, self._holder_name(self._seats[seat_id])

    def wait(self, seat_id, name):
        """특정 좌석에 대해 취소표 알림 대기 등록."""
        self._check_seat(seat_id)
        self._expire_hold_if_needed(seat_id)
        state = self._seats[seat_id]
        if state is None:
            raise ValueError("Seat is available now. Just reserve it.")
        if state[1] == name:
            raise ValueError("You already hold this seat.")
        if name in self._waitlist[seat_id]:
            raise ValueError("You are already on the waitlist.")
        self._waitlist[seat_id].append(name)
        return seat_id, len(self._waitlist[seat_id])  # (좌석, 대기순번)

    def unwait(self, seat_id, name):
        self._check_seat(seat_id)
        if name not in self._waitlist[seat_id]:
            raise ValueError("You are not on the waitlist.")
        self._waitlist[seat_id].remove(name)
        return seat_id, name

    def waitlist(self, seat_id):
        self._check_seat(seat_id)
        return seat_id, list(self._waitlist[seat_id])

    def stats(self):
        reserved = sum(
            1 for s in self._seats.values()
            if isinstance(s, tuple) and s[0] == "reserved"
        )
        total = len(self._seats)
        waiting = sum(len(q) for q in self._waitlist.values())
        return {
            "total": total,
            "reserved": reserved,
            "available": total - reserved,
            "waiting": waiting,
        }
