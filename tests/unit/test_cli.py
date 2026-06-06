import pytest

from seat_reservation_system import cli


def run_commands(monkeypatch, capsys, commands):
    command_iter = iter(commands)

    # CLI 입력을 사람이 직접 치는 대신 테스트 명령 목록으로 대체합니다.
    def fake_input(_prompt):
        return next(command_iter)

    monkeypatch.setattr("builtins.input", fake_input)
    cli.run_cli()
    return capsys.readouterr().out


# 사용자가 입력하는 실제 명령 흐름에서도 예약과 취소 상태가 이어지는지 확인합니다.
def test_cli_reserve_status_cancel_flow(monkeypatch, capsys):
    output = run_commands(
        monkeypatch,
        capsys,
        [
            "reserve 3 Alex",
            "status 3",
            "cancel 3 Alex",
            "status 3",
            "exit",
        ],
    )

    assert output.count("Seat 3: reserved by Alex") == 2
    assert "Seat 3: available" in output


# 예약과 취소가 CLI의 통계 출력에 반영되는지 확인합니다.
def test_cli_stats_update_after_reserve_and_cancel(monkeypatch, capsys):
    output = run_commands(
        monkeypatch,
        capsys,
        [
            "stats",
            "reserve 1 Alex",
            "reserve 2 Mina",
            "stats",
            "cancel 1 Alex",
            "stats",
            "exit",
        ],
    )

    assert "Total: 20, Reserved: 0, Available: 20" in output
    assert "Total: 20, Reserved: 2, Available: 18" in output
    assert "Total: 20, Reserved: 1, Available: 19" in output


# 중복 예약 시도가 기존 예약자를 덮어쓰지 못하도록 확인합니다.
def test_cli_rejects_duplicate_reservation_and_keeps_original_owner(
    monkeypatch, capsys
):
    output = run_commands(
        monkeypatch,
        capsys,
        [
            "reserve 1 Alex",
            "reserve 1 Mina",
            "status 1",
            "exit",
        ],
    )

    assert "Error: Seat is already reserved." in output
    assert "Seat 1: reserved by Alex" in output
    assert "Seat 1: reserved by Mina" not in output


# 예약자 이름이 다르면 CLI에서도 취소되지 않고 기존 예약이 유지되어야 합니다.
def test_cli_rejects_wrong_cancel_name_and_keeps_reservation(monkeypatch, capsys):
    output = run_commands(
        monkeypatch,
        capsys,
        [
            "reserve 1 Alex",
            "cancel 1 Mina",
            "status 1",
            "exit",
        ],
    )

    assert "Error: Name does not match the reservation." in output
    assert output.count("Seat 1: reserved by Alex") == 2
    assert "Seat 1: available" not in output


@pytest.mark.parametrize(
    ("command", "message"),
    [
        ("reserve 99 Alex", "Error: Seat does not exist."),
        ("cancel 1 Alex", "Error: Seat is not reserved."),
        ("reserve 1", "Error: Usage: reserve requires 2 argument(s)."),
        ("cancel", "Error: Usage: cancel requires 1 argument(s)."),
        ("status", "Error: Usage: status requires 1 argument(s)."),
        ("wat", "Unknown command. Type 'help' for commands."),
    ],
)
# 잘못된 입력도 사용자에게 명확한 오류 메시지로 안내되는지 확인합니다.
def test_cli_prints_clear_errors_for_invalid_commands(
    monkeypatch, capsys, command, message
):
    output = run_commands(monkeypatch, capsys, [command, "exit"])

    assert message in output
