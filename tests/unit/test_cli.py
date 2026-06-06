import pytest

from seat_reservation_system import cli


def run_commands(monkeypatch, capsys, commands):
    command_iter = iter(commands)

    def fake_input(_prompt):
        return next(command_iter)

    monkeypatch.setattr("builtins.input", fake_input)
    cli.run_cli()
    return capsys.readouterr().out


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
def test_cli_prints_clear_errors_for_invalid_commands(
    monkeypatch, capsys, command, message
):
    output = run_commands(monkeypatch, capsys, [command, "exit"])

    assert message in output
