from seat_reservation_system.cli import run_cli

def main() -> None:
    try:
        run_cli()
    except KeyboardInterrupt:
        # 사용자가 예매 도중 강제 종료(Ctrl+C)를 시도했을 때 에러 없이 안전하게 종료
        print("\n[시스템 알림] 좌석 예매 시스템이 안전하게 종료되었습니다.")
    except Exception as e:
        # 기타 알 수 없는 치명적인 에러가 발생했을 때 프로그램 강제 다운 방어
        print(f"\n[시스템 오류] 예기치 못한 문제가 발생했습니다: {e}")

if __name__ == "__main__":
    main()