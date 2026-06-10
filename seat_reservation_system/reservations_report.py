# reservations_report.py
from datetime import date
from typing import Dict, Any
import json
import csv
import os

class DailyReservationReporter:
    def __init__(self, store, log_path: str = "reservations.log", csv_path: str = "reservations_today.csv"):
        self.store = store
        self.log_path = log_path
        self.csv_path = csv_path

    def _today_key(self) -> str:
        return date.today().isoformat()

    def generate_summary(self) -> Dict[str, Any]:
        stats = self.store.stats()
        today = self._today_key()
        summary = {
            "date": today,
            "total": stats["total"],
            "reserved": stats["reserved"],
            "available": stats["available"],
        }
        return summary

    def save_summary_json(self, summary: Dict[str, Any]):
        # 로그에 JSON 한 줄로 남김
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(summary, ensure_ascii=False) + "\n")

    def to_text(self, summary: Dict[str, Any]) -> str:
        return (
            f"Date: {summary['date']}, Total: {summary['total']}, "
            f"Reserved: {summary['reserved']}, Available: {summary['available']}"
        )

    def save_summary_csv(self, summary: Dict[str, Any]):
        file_exists = os.path.exists(self.csv_path)
        with open(self.csv_path, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(summary.keys()))
            if not file_exists:
                writer.writeheader()
            writer.writerow(summary)

    def export_text_and_csv(self, summary: Dict[str, Any]):
        # 간단한 텍스트 파일로도 저장(Optional)
        with open("reservations_today.txt", "w", encoding="utf-8") as f:
            f.write(self.to_text(summary) + "\n")
        self.save_summary_csv(summary)

# 사용 예시: CLI에서 사용하도록 설계
if __name__ == "__main__":
    from seat_reservation_system.seat_store import SeatStore
    from seat_reservation_system.seats import SEAT_IDS

    store = SeatStore(SEAT_IDS)
    reporter = DailyReservationReporter(store)

    summary = reporter.generate_summary()
    print(reporter.to_text(summary))
    reporter.save_summary_json(summary)
    reporter.export_text_and_csv(summary)
