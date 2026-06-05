import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from seat_reservation_system.cli import run_cli

def main() -> None:
    run_cli()


if __name__ == "__main__":
    main()
