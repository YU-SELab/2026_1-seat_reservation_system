import json
import os

# 예약 내역을 저장/불러올 기본 파일 경로.
DEFAULT_PATH = "reservations.json"


def save_reservations(store, path=DEFAULT_PATH):
    """현재 예약 상태를 JSON 파일로 저장합니다.

    store.to_dict()로 직렬화한 좌석 정보를 사람이 읽기 쉬운 형태로 씁니다.
    한글 이름이 깨지지 않도록 ensure_ascii=False로 저장합니다.
    """
    with open(path, "w", encoding="utf-8") as f:
        json.dump(store.to_dict(), f, ensure_ascii=False, indent=2)


def load_reservations(store, path=DEFAULT_PATH):
    """JSON 파일에서 예약 상태를 불러와 store에 반영합니다.

    파일이 없으면 아무 것도 하지 않고 False를 돌려줍니다.
    성공적으로 불러오면 True를 돌려줍니다.
    """
    if not os.path.exists(path):
        return False
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    store.load_dict(data)
    return True
