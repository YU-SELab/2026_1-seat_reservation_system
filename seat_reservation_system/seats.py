#ZONES 딕셔너리 추가-> A(1,10),B(11,15),C(16,20)까지 분리
ZONES={
    "A":list(range(1,10)),
    "B":list(range(10,15)),
    "C":list(range(15,21)),
    }
SEAT_IDS = [sid for ids in ZONES.values() for sid in  ids]

