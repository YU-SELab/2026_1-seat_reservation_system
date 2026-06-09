from seat_reservation_system.cli import run_cli


def main() -> None:
    run_cli()


if __name__ == "__main__":
    main()


def get_seat_grade_and_price(seat_str):
    """
    입력받은 좌석 번호의 첫 글자(행)를 분석하여 등급과 가격을 다르게 적용하는 기능
    """
    if not seat_str:
        return 10000
        
    # 좌석 번호의 첫 글자를 대문자로 추출 (예: 'A3' -> 'A')
    row_char = str(seat_str).strip().upper()[0]
    
    # A, B열은 프리미엄석(15,000원), 나머지는 일반석(10,000원) 처리
    if row_char in ['A', 'B']:
        seat_grade = "프리미엄 VIP석"
        seat_price = 15000
    else:
        seat_grade = "일반석"
        seat_price = 10000
        
    print(f"ℹ️ [안내] 선택하신 좌석은 [{seat_grade}]이며, 요금은 {seat_price:,}원입니다.")
    return seat_price