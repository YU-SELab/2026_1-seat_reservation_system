from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS, get_seat_info


def test_reserve_and_cancel_flow():
    store = SeatStore([1, 2])

    seat_id, name = store.reserve(1, "Alex")
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.status(1)
    assert (seat_id, name) == (1, "Alex")

    seat_id, name = store.cancel(1, "Alex")
    assert (seat_id, name) == (1, None)


def test_stats_counts_reserved_and_available():
    store = SeatStore([5, 6, 7])
    store.reserve(5, "Mina")

    assert store.stats() == {
        "total": 3,
        "reserved": 1,
        "available": 2,
        "reserved_revenue": 14000,
    }


def test_default_seats_are_divided_into_nine_zones_with_four_seats_each():
    assert SEAT_IDS == list(range(1, 37))

    assert get_seat_info(1).zone_label == "앞/좌측"
    assert get_seat_info(5).zone_label == "앞/중앙"
    assert get_seat_info(17).zone_label == "중간/중앙"
    assert get_seat_info(29).zone_label == "뒤/중앙"
    assert get_seat_info(36).zone_label == "뒤/우측"

    assert get_seat_info(1).zone_number == 1
    assert get_seat_info(5).zone_number == 2
    assert get_seat_info(17).zone_number == 5
    assert get_seat_info(29).zone_number == 8
    assert get_seat_info(36).zone_number == 9


def test_front_middle_back_price_order_and_center_surcharge():
    assert get_seat_info(1).price == 13000
    assert get_seat_info(5).price == 14000
    assert get_seat_info(13).price == 11000
    assert get_seat_info(17).price == 12000
    assert get_seat_info(25).price == 9000
    assert get_seat_info(29).price == 10000

    assert get_seat_info(1).price > get_seat_info(13).price > get_seat_info(25).price
    assert get_seat_info(5).price > get_seat_info(1).price
    assert get_seat_info(17).price > get_seat_info(13).price
    assert get_seat_info(29).price > get_seat_info(25).price


def test_seat_detail_includes_zone_number_zone_seat_number_and_price():
    store = SeatStore(SEAT_IDS)
    store.reserve(17, "Alex")

    assert store.seat_detail(17) == {
        "seat_id": 17,
        "name": "Alex",
        "status": "reserved",
        "row_zone": "중간",
        "column_zone": "중앙",
        "zone": "중간/중앙",
        "zone_number": 5,
        "zone_seat_number": 1,
        "price": 12000,
    }


def test_list_seat_sections_groups_four_seats_per_zone():
    store = SeatStore(SEAT_IDS)

    sections = store.list_seat_sections()

    assert len(sections) == 9
    assert sections[0]["zone"] == "앞/좌측"
    assert [seat["seat_id"] for seat in sections[0]["seats"]] == [1, 2, 3, 4]
    assert sections[4]["zone"] == "중간/중앙"
    assert [seat["seat_id"] for seat in sections[4]["seats"]] == [17, 18, 19, 20]


def test_print_seat_layout_uses_row_order_with_zone_separators(capsys):
    from seat_reservation_system.cli import _print_seat_layout

    store = SeatStore(SEAT_IDS)
    _print_seat_layout(store.list_seat_sections())

    output = capsys.readouterr().out
    assert "[01] [02] [03] [04] | [05] [06] [07] [08] | [09] [10] [11] [12]" in output
    assert "[13] [14] [15] [16] | [17] [18] [19] [20] | [21] [22] [23] [24]" in output
    assert "[25] [26] [27] [28] | [29] [30] [31] [32] | [33] [34] [35] [36]" in output


def test_print_seat_layout_shows_x_instead_of_number_when_reserved(capsys):
    from seat_reservation_system.cli import _print_seat_layout

    store = SeatStore(SEAT_IDS)
    store.reserve(5, "Alex")
    _print_seat_layout(store.list_seat_sections())

    output = capsys.readouterr().out
    assert "[01] [02] [03] [04] | [X] [06] [07] [08] | [09] [10] [11] [12]" in output
    assert ":O" not in output
    assert ":X" not in output


def test_print_seat_layout_does_not_show_prices(capsys):
    from seat_reservation_system.cli import _print_seat_layout

    store = SeatStore(SEAT_IDS)
    _print_seat_layout(store.list_seat_sections())

    output = capsys.readouterr().out
    assert "13000원" not in output
    assert "14000원" not in output
    assert "12000원" not in output
    assert "10000원" not in output
    assert "9000원" not in output


def test_print_seat_layout_aligns_zone_description_with_seat_columns(capsys):
    from seat_reservation_system.cli import _print_seat_layout

    store = SeatStore(SEAT_IDS)
    _print_seat_layout(store.list_seat_sections())

    output = capsys.readouterr().out
    assert "Zone 1  좌측 01~04  | Zone 2  중앙 05~08  | Zone 3  우측 09~12" in output
    assert "Zone 4  좌측 13~16  | Zone 5  중앙 17~20  | Zone 6  우측 21~24" in output
    assert "Zone 7  좌측 25~28  | Zone 8  중앙 29~32  | Zone 9  우측 33~36" in output
