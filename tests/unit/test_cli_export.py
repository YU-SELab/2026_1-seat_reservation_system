import csv
import json

import pytest

from seat_reservation_system.cli import _export_reservations
from seat_reservation_system.seat_store import SeatStore


def test_export_reservations_to_json(tmp_path):
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")

    output_path = tmp_path / "reservations.json"

    _export_reservations(store, "json", output_path)

    assert json.loads(output_path.read_text(encoding="utf-8")) == [
        {"seat_id": 1, "reserved": True, "reserved_by": "Alex"},
        {"seat_id": 2, "reserved": False, "reserved_by": ""},
    ]


def test_export_reservations_to_csv(tmp_path):
    store = SeatStore([1, 2])
    store.reserve(1, "Alex")

    output_path = tmp_path / "reservations.csv"

    _export_reservations(store, "csv", output_path)

    with output_path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert rows == [
        {"seat_id": "1", "reserved": "True", "reserved_by": "Alex"},
        {"seat_id": "2", "reserved": "False", "reserved_by": ""},
    ]


def test_export_reservations_rejects_unknown_format(tmp_path):
    store = SeatStore([1])

    with pytest.raises(ValueError, match="Export format must be csv or json."):
        _export_reservations(store, "txt", tmp_path / "reservations.txt")