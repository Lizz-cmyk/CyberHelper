
import csv
from datetime import datetime
from collections import defaultdict
from pathlib import Path

FILE = Path(__file__).parent / "process_events.csv"

if not FILE.exists():
    print("Сначала запустите агента и задайте вопросы.")
    raise SystemExit

cases = defaultdict(list)
transitions = defaultdict(list)

with open(FILE, encoding="utf-8") as f:
    for row in csv.DictReader(f):
        cases[row["case_id"]].append(row)

for events in cases.values():
    events.sort(key=lambda e: e["timestamp"])

    for previous, current in zip(events, events[1:]):
        start = datetime.fromisoformat(previous["timestamp"])
        end = datetime.fromisoformat(current["timestamp"])

        duration = (end - start).total_seconds()

        transition = (
            previous["activity"] + " -> " +
            current["activity"]
        )

        transitions[transition].append(duration)

averages = {}

print("АНАЛИЗ ДЛИТЕЛЬНОСТИ ПЕРЕХОДОВ")

for transition, durations in transitions.items():
    average = sum(durations) / len(durations)
    averages[transition] = average

    print(f"{transition}: {average:.6f} сек.")

if averages:
    longest = max(averages, key=averages.get)

    print("\nСамый длительный переход:", longest)
    print(f"Среднее время: {averages[longest]:.6f} сек.")
else:
    print("Недостаточно данных.")
