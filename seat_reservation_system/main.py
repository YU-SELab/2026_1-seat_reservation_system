from seat_reservation_system.cli import run_cli


def main() -> None:
    run_cli()


if __name__ == "__main__":
    main()


import datetime

def generate_receipt_file(seat_position, price=12000):
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "reservation_receipt.txt"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write("=========================================\n")
        f.write("        ★ 좌석 예매 완료 영수증 ★       \n")
        f.write("=========================================\n")
        f.write(f"▶ 발급 일시 : {current_time}\n")
        f.write(f"▶ 예약 좌석 : {seat_position}\n")
        f.write(f"▶ 결제 금액 : {price:,}원\n")
        f.write("=========================================\n")
        f.write(" 이용해 주셔서 감사합니다. 즐거운 관람 되세요!\n")
    
    print(f"\n📢 시스템: 영수증이 '{filename}' 파일로 저장되었습니다.")