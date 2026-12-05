import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "knowledge_base.json"

def load_knowledge_base():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        knowledge_base = json.load(file)

    return knowledge_base
def find_answer(user_question, knowledge_base):
    for item in knowledge_base:
        if user_question.lower() == item["question"].lower():
            return item["answer"]

    return None

if __name__ == "__main__":
    base = load_knowledge_base()

    question = input("Введи вопрос: ")
    answer = find_answer(question, base)

    if answer:
        print("Ответ:", answer)
    else:
        print("К сожалению, ответа в базе знаний нет.")