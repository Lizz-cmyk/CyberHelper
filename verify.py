import json
from pathlib import Path
import hashlib
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "events.jsonl"
events = []
with open(DATA_FILE, "r", encoding="utf-8") as file:
    for line in file:
        event = json.loads(line)
        events.append(event)
for i in range(1, len(events)):
    if events[i]["previous_hash"] != events[i-1]["current_hash"]:
        print ("Целостность цепочки нарушена, в журнал внесены изменения")
        break
else:
    for event in events:
        copy_ev = event.copy()
        copy_ev.pop("current_hash")
        current_hash = event["current_hash"]
        jsev = json.dumps(copy_ev)
        evbyt = jsev.encode("utf-8")
        checkhash = hashlib.sha256(evbyt).hexdigest()
        if checkhash != current_hash:
            print ("Хэши не совпадают, записи были изменены ")
            break           
    else:
        print("Все в порядке, журнал не был изменен, целостность цепочки не нарушена")


