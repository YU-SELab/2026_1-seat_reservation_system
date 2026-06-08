from collections import defaultdict, deque
from datetime import datetime


class Notifier:
    """사용자별 알림 큐. CLI에서는 print로 즉시 출력하고,
    나중에 확인할 수 있도록 미확인 알림도 보관한다."""

    def __init__(self):
        self._inbox = defaultdict(deque)

    def push(self, user, message):
        stamp = datetime.now().strftime("%H:%M:%S")
        full = f"[{stamp}] {message}"
        self._inbox[user].append(full)
        print(f"\n🔔 [알림→{user}] {full}")

    def drain(self, user):
        msgs = list(self._inbox[user])
        self._inbox[user].clear()
        return msgs

    def unread_count(self, user):
        return len(self._inbox[user])
