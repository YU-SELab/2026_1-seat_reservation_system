import pytest
 
from seat_reservation_system.seat_store import SeatStore
 
 
def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2])
    seat_id, name = store.reserve(1, "Alex")
    assert (seat_id, name) == (1, "Alex")
    seat_id, name = store.cancel(1, "Alex")
    assert (seat_id, name) == (1, None)
 
 
def test_stats_counts_reserved_and_available():
    store = SeatStore([1, 2, 3])
    store.reserve(2, "Mina")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}
 
 
def test_blacklist_add_blocks_reservation():
    """블랙리스트에 등록된 이름은 예약을 거부한다."""
    store = SeatStore([1, 2])
    store.blacklist_add("BadGuy", "no-show")
    with pytest.raises(ValueError, match="blacklisted"):
        store.reserve(1, "BadGuy")
 
 
def test_blacklist_add_with_reason():
    """블랙리스트 등록 시 이유가 저장된다."""
    store = SeatStore([1])
    store.blacklist_add("TestUser", "repeated cancellation")
    entries = store.blacklist_list()
    assert ("TestUser", "repeated cancellation") in entries
 
 
def test_blacklist_add_no_reason_uses_default():
    """이유 없이 등록하면 기본 이유가 저장된다."""
    store = SeatStore([1])
    store.blacklist_add("NoReason")
    entries = store.blacklist_list()
    assert entries[0][1] == "no reason given"
 
 
def test_blacklist_remove_allows_reservation():
    """블랙리스트에서 해제된 이름은 다시 예약할 수 있다."""
    store = SeatStore([1])
    store.blacklist_add("TempBan", "test")
    store.blacklist_remove("TempBan")
    seat_id, name = store.reserve(1, "TempBan")
    assert name == "TempBan"
 
 
def test_blacklist_remove_nonexistent_raises():
    """블랙리스트에 없는 이름 해제 시 ValueError가 발생한다."""
    store = SeatStore([1])
    with pytest.raises(ValueError, match="not in the blacklist"):
        store.blacklist_remove("Nobody")
 
 
def test_blacklist_list_sorted_by_name():
    """블랙리스트 목록은 이름 순으로 정렬된다."""
    store = SeatStore([1])
    store.blacklist_add("Charlie", "test")
    store.blacklist_add("Alice", "test")
    store.blacklist_add("Bob", "test")
    names = [name for name, _ in store.blacklist_list()]
    assert names == sorted(names)
 
 
def test_blacklist_add_empty_name_raises():
    """빈 이름으로 블랙리스트 등록 시 ValueError가 발생한다."""
    store = SeatStore([1])
    with pytest.raises(ValueError, match="must not be empty"):
        store.blacklist_add("")


def test_blacklist_add_duplicate_raises():
    store = SeatStore([1])
    store.blacklist_add("DupUser", "first time")
    with pytest.raises(ValueError, match="already in the blacklist"):
        store.blacklist_add("DupUser", "second time")