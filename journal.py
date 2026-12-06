import json
import uuid
from datetime import datetime
from pathlib import Path
import hashlib
BASE_DIR = Path(__file__).resolve().parent
EVENTS_FILE = BASE_DIR / "events.jsonl"
def log_event(category, action):
    event = {
        "case_id": str(uuid.uuid4()),
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "category": category,
        "action": action
    }
    if not EVENTS_FILE.exists() or EVENTS_FILE.stat().st_size == 0:
        previous_hash = ""
        print("Журнала с записями еще не существует или он пуст")
    else: 
        last_event = None
        with open(EVENTS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                last_event = json.loads(line)   
        previous_hash = last_event["current_hash"]
    event["previous_hash"] = previous_hash
    jevent = json.dumps(event)
    jevent = jevent.encode("utf-8")
    current_hash = hashlib.sha256(jevent).hexdigest()
    event["current_hash"] = current_hash
    previous_hash = current_hash
    with open(EVENTS_FILE, "a", encoding="utf-8") as file:
        json.dump(event, file, ensure_ascii=False)
        file.write("\n")


