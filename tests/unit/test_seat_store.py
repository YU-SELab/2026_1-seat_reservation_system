import os
import pytest
from seat_reservation_system.seat_store import SeatStore

TEST_FILE = "test_seats.json"

@pytest.fixture(autouse=True)
def cleanup_testfile():
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)
    yield
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2], file_path=TEST_FILE)
    seat_id, name = store.reserve(1, "Alex")
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.status(1)
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.cancel(1, "Alex")
    assert (seat_id, name) == (1, None)


def test_stats_counts_reserved_and_available():
    store = SeatStore([1, 2, 3], file_path=TEST_FILE)
    store.reserve(2, "Mina")
    assert store.stats() == {"total": 3, "reserved": 1, "available": 2}
