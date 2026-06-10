import json

from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.storage import load_reservations, save_reservations


def test_to_dict_and_load_dict_round_trip():
    store = SeatStore([1, 2, 3])
    store.reserve(1, "Alex")
    store.reserve(3, "Mina")

    restored = SeatStore([1, 2, 3])
    restored.load_dict(store.to_dict())

    assert restored.status(1) == (1, "Alex")
    assert restored.status(2) == (2, None)
    assert restored.status(3) == (3, "Mina")


def test_save_and_load_reservations_round_trip(tmp_path):
    path = tmp_path / "reservations.json"
    store = SeatStore([1, 2])
    store.reserve(2, "Mina")
    save_reservations(store, str(path))

    assert path.exists()

    restored = SeatStore([1, 2])
    loaded = load_reservations(restored, str(path))

    assert loaded is True
    assert restored.status(2) == (2, "Mina")
    assert restored.stats() == {"total": 2, "reserved": 1, "available": 1}


def test_load_missing_file_returns_false(tmp_path):
    path = tmp_path / "does_not_exist.json"
    store = SeatStore([1, 2])

    assert load_reservations(store, str(path)) is False
    # 파일이 없으면 기존 상태가 그대로 유지되어야 합니다.
    assert store.stats()["reserved"] == 0


def test_saved_file_is_valid_json_with_korean_name(tmp_path):
    path = tmp_path / "reservations.json"
    store = SeatStore([1, 2, 3])
    store.reserve(1, "민수")
    save_reservations(store, str(path))

    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["seats"]["1"] == "민수"
    assert data["seats"]["2"] is None
