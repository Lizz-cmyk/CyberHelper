import csv
from datetime import datetime
from pathlib import Path

FILE = Path(__file__).parent / "process_events.csv"


def log_activity(case_id, activity):
    new_file = not FILE.exists() or FILE.stat().st_size == 0

    with open(FILE, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)

        if new_file:
            writer.writerow(["case_id", "activity", "timestamp"])

        writer.writerow([
            case_id,
            activity,
            datetime.now().astimezone().isoformat(timespec="microseconds")
        ])
