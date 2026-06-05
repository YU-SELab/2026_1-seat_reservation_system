# 좌석 등급별 가격 책정
TIER_PRICES = {
    "VIP": 50000,
    "Standard": 30000,
    "Economy": 20000
}

# 1~5번 VIP, 6~15번 Standard, 16~20번 Economy
SEAT_CONFIG = {}
for i in range(1, 21):
    if i <= 5:
        tier = "VIP"
    elif i <= 15:
        tier = "Standard"
    else:
        tier = "Economy"
    SEAT_CONFIG[i] = {"tier": tier, "price": TIER_PRICES[tier]}