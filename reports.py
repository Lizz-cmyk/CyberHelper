import json
from pathlib import Path
from collections import Counter
import csv

BASE_DIR = Path(__file__).resolve().parent
EVENTS_FILE = BASE_DIR / "events.jsonl"
CSV_FILE = BASE_DIR / "events.csv"


def generate_report():
    if not EVENTS_FILE.exists():
        return "Журнал событий пока пуст."

    categories = Counter()
    actions = Counter()
    total = 0

    with open(EVENTS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue

            categories[event.get("category", "unknown")] += 1
            actions[event.get("action", "unknown")] += 1
            total += 1

    report = [
        "===== ОТЧЁТ КИБЕРПОМОЩНИКА =====",
        f"Всего обращений: {total}",
        "",
        "По категориям:",
        f"Вопросы: {categories['question']}",
        f"Угрозы: {categories['threat']}",
        f"Жалобы: {categories['complaint']}",
        f"Другие сообщения: {categories['other']}",
        "",
        "По действиям:",
        f"Ответ дан: {actions['answered']}",
        f"Передано специалисту: {actions['handed_to_human']}",
        f"Отказ: {actions['refused']}",
        "=============================="
    ]

    return "\n".join(report)
CSV_FILE = BASE_DIR / "events.csv"


def export_events():
    if not EVENTS_FILE.exists():
        return "Журнал событий пока пуст."

    with open(EVENTS_FILE, "r", encoding="utf-8") as source:
        events = []

        for line in source:
            if not line.strip():
                continue

            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    if not events:
        return "В журнале нет корректных событий."

    with open(CSV_FILE, "w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(
            target,
            fieldnames=[
                "case_id",
                "timestamp",
                "category",
                "action",
                "previous_hash",
                "current_hash"
    ]
)

        writer.writeheader()
        writer.writerows(events)

    return f"Экспорт завершён. Файл сохранён: {CSV_FILE.name}"
