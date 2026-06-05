import json  #JSON을 불러오기 위한 import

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
    
    #신규추가 JSON export(저장) 구현
    def export_json(self, file_name):
        """
        코드 설명 :
        JSON으로 local에 저장
        현재 정보인 self._seats는 id를 받아 쭉 저장하는 용도
        즉 key : value의 형태를 띠고 있으니
        JSON(데이터 포맷)으로 key와 value를 저장
        """
        try:
            # 파일을 쓰기모드 'w'와 utf-8로 안전히 쓰기
            with open(file_name, 'w', encoding='utf-8') as jsonf:
                # 들여쓰기 indent=4와 ascii=False로 이스케이프 시퀀스 끄기
                json.dump(self._seats, jsonf, indent=4, ensure_ascii=False)
                # 이후 읽기 구현할 때, utf-8로 읽을 것 #
        except IOError as e:
            # 파일 쓰기 과정에서 오류가 발생한 경우 예외를 발생시키거나 처리
            raise ValueError(f"파일을 저장하는 중 오류가 발생했습니다: {e}")
        
    #JSON import(불러오기) 구현
    def import_json(self, file_name):
        """
        코드 설명 :
        JSON을 불러오기
        파일이 없다면 조용히 continue
        """
        import os
        #초기실행 시, 파일이 없으면 넘어감
        if not os.path.exists(file_name):
            return
        
        try:
            #똑같이 'r'로 읽고, 위에 따라 utf-8로 읽기
            with open(file_name, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # JSON에서 가져온 키(문자열)를 기존의 정수형 키와 매칭하여 복원
            # i == index(id), j == value(name)
            for i, j in data.items():
                try:
                    seat_id = int(i)  # "1" -> 1 변환
                except ValueError:
                    seat_id = j       # 변환 실패 시 문자열 키 유지

                #id가 실제로 존재할 때만 좌석 넣기
                if seat_id in self._seats:
                    self._seats[seat_id] = j
        
        except Exception as e:
            raise ValueError(f"파일을 불러오는 중 오류가 발생했습니다: {e}")