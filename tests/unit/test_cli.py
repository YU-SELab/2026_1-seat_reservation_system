from seat_reservation_system.cli import run_cli


def test_find_command_prints_matching_reservations(monkeypatch, capsys):
    commands = iter(
        [
            "reserve 3 Alex",
            "reserve 7 Alexa",
            "reserve 9 Mina",
            "find alex",
            "exit",
        ]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(commands))

    run_cli()

    output = capsys.readouterr().out
    assert "Seat 3: reserved by Alex" in output
    assert "Seat 7: reserved by Alexa" in output
    assert output.count("Seat 9: reserved by Mina") == 1


def test_find_command_reports_when_no_reservation_matches(monkeypatch, capsys):
    commands = iter(["find Alex", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(commands))

    run_cli()

    output = capsys.readouterr().out
    assert "No reservations found for 'Alex'." in output
