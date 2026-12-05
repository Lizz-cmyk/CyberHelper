import json
import uuid
from datetime import datetime
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
EVENTS_FILE = BASE_DIR / "events.jsonl"
print("Путь к журналу:", EVENTS_FILE)

def log_event(category, action):
    print("Журнал вызван!", category, action)
    event = {
        "case_id": str(uuid.uuid4()),
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "category": category,
        "action": action
    }

    with open(EVENTS_FILE, "a", encoding="utf-8") as file:
        json.dump(event, file, ensure_ascii=False)
        file.write("\n")


