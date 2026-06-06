class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}
        self._blacklist: dict[str, str] = {}  # name -> reason
 
    def list_seats(self):
        return self._seats.items()
 
    def reserve(self, seat_id, name):
        if name in self._blacklist:
            reason = self._blacklist[name]
            raise ValueError(f"'{name}' is blacklisted. Reason: {reason}")
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        return seat_id, name
 
    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None
 
    def status(self, seat_id):
        return seat_id, self._get(seat_id)
 
    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}
 
    def blacklist_add(self, name: str, reason: str = "no reason given") -> None:
        """예약자를 블랙리스트에 등록한다.
 
        블랙리스트에 등록된 이름은 예약이 거부된다.
 
        Args:
            name: 블랙리스트에 등록할 예약자 이름.
            reason: 등록 이유. 생략하면 'no reason given' 으로 기록된다.
 
        Raises:
            ValueError: name이 빈 문자열인 경우.
        """
        if not name or not name.strip():
            raise ValueError("Name must not be empty.")
       
        if name in self._blacklist:
            raise ValueError(f"'{name}' is already in the blacklist.")

        self._blacklist[name.strip()] = reason.strip() if reason.strip() else "no reason given"

 
    def blacklist_remove(self, name: str) -> None:
        """예약자를 블랙리스트에서 해제한다.
 
        Args:
            name: 해제할 예약자 이름.
 
        Raises:
            ValueError: name이 블랙리스트에 없는 경우.
        """
        if name not in self._blacklist:
            raise ValueError(f"'{name}' is not in the blacklist.")
        del self._blacklist[name]
 
    def blacklist_list(self) -> list[tuple[str, str]]:
        """블랙리스트 목록을 이름 순으로 반환한다.
 
        Returns:
            (name, reason) 튜플의 리스트.
        """
        return sorted(self._blacklist.items(), key=lambda item: item[0])
 
    def search_by_name(self, query: str) -> list[tuple]:
        if not query or not query.strip():
            raise ValueError("Search query must not be empty.")
        lower_query = query.strip().lower()
        results = [
            (seat_id, name)
            for seat_id, name in self._seats.items()
            if name is not None and lower_query in name.lower()
        ]
        return sorted(results, key=lambda item: item[0])
 
    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]