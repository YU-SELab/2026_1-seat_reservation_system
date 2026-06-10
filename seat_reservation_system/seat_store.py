class SeatStore:
    def __init__(self, seat_ids):
        self._seats = {seat_id: None for seat_id in seat_ids}

    def list_seats(self):
        return self._seats.items()

    def reserve(self, seat_id, name):
        current = self._get(seat_id)
        if current is not None:
            raise ValueError("Seat is already reserved.")
        self._seats[seat_id] = name
        return seat_id, name

    def cancel(self, seat_id, name=None):
        current = self._get(seat_id)
        if current is None:
            raise ValueError("Seat is not reserved.")
        if name and current != name:
            raise ValueError("Name does not match the reservation.")
        self._seats[seat_id] = None
        return seat_id, None

    def status(self, seat_id):
        return seat_id, self._get(seat_id)

    def stats(self):
        reserved = sum(1 for name in self._seats.values() if name)
        total = len(self._seats)
        return {"total": total, "reserved": reserved, "available": total - reserved}

    def _get(self, seat_id):
        if seat_id not in self._seats:
            raise ValueError("Seat does not exist.")
        return self._seats[seat_id]

import json
import os

ZONE_PRICING = {
    "A": {"grade": "VIP석", "price": 150000},
    "B": {"grade": "R석", "price": 120000},
    "C": {"grade": "S석", "price": 90000},
    "D": {"grade": "일반석", "price": 60000},
    "E": {"grade": "일반석", "price": 60000}
}

def get_seat_grade_and_price(seat_info):
    """[좌석 등급과 가격 계산] 좌석 번호의 앞글자를 분석해 등급과 가격 반환"""
    if not seat_info:
        return {"grade": "일반석", "price": 60000}
    
    row_letter = seat_info[0].upper()
    return ZONE_PRICING.get(row_letter, {"grade": "일반석", "price": 60000})

def save_reservation_to_json(username, seat_info):
    """[예약 내역 JSON 저장] 예약 내역을 고유 ID를 부여하여 데이터베이스 형식으로 저장"""
    file_name = "reservations.json"
    current_data = []

    if os.path.exists(file_name):
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                current_data = json.load(f)
        except (json.JSONDecodeError, PermissionError):
            current_data = []

    pricing = get_seat_grade_and_price(seat_info)

    new_reservation = {
        "reservation_id": len(current_data) + 1,
        "username": username.strip(),
        "seat": seat_info.strip().upper(),
        "zone": seat_info[0].upper(),
        "grade": pricing["grade"],
        "price": pricing["price"]
    }
    current_data.append(new_reservation)

    try:
        with open(file_name, "w", encoding="utf-8") as f:
            json.dump(current_data, f, ensure_ascii=False, indent=4)
        print(f"[{username}]님의 [{seat_info}] 좌석 예매 데이터가 JSON에 안전하게 기록되었습니다.")
    except Exception as e:
        print(f"파일 저장 중 오류 발생: {e}")

def search_reservation_by_name(username):
    """[예약자 이름 검색 기능] JSON 데이터를 탐색해 특정 유저의 예매 현황과 총 결제 금액 출력"""
    file_name = "reservations.json"
    
    print("\n" + "="*50)
    print(f"[{username}] 님의 실시간 예매 데이터베이스 검색")
    print("="*50)

    if not os.path.exists(file_name):
        print("등록된 예약 데이터가 없습니다.")
        print("="*50 + "\n")
        return []

    try:
        with open(file_name, "r", encoding="utf-8") as f:
            reservations = json.load(f)
    except Exception:
        print("데이터베이스 파일을 읽는 중 오류가 발생했습니다.")
        print("="*50 + "\n")
        return []

    user_records = [r for r in reservations if r["username"].lower() == username.strip().lower()]

    if not user_records:
        print(f" 정보: 입력하신 이름 [{username}]으로 된 예약 내역을 찾을 수 없습니다.")
    else:
        total_payment = 0
        for r in user_records:
            print(f"[예약 번호: {r['reservation_id']}]")
            print(f"   · 지정 좌석: {r['seat']} 구역 ({r['grade']})")
            print(f"   · 티켓 금액: {r['price']:,}원")
            total_payment += r["price"]
        print("-"*50)
        print(f"총 결제 금액 합산: {total_payment:,}원")
    
    print("="*50 + "\n")
    return user_records
