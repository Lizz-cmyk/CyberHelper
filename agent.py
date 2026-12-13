from knowledge_base import load_knowledge_base, find_answer
from classifier import classify_message
from journal import log_event
from rules import check_rules
from ai_client import get_ai_answer

def process_message(user_message):
    category = classify_message(user_message)
    rule_result = check_rules(user_message)
    if rule_result == "refuse":
        log_event(category, "refused")
        return "Я не могу помогать со взломом, созданием вредоносных программ и обходом защиты."

    if category == "threat":
        log_event(category, "handed_to_human")
        return "Похоже, ты столкнулся с угрозой. Передаю обращение специалисту."

    if category == "complaint":
        log_event(category, "handed_to_human")
        return "Извини за неудобства. Передаю твою жалобу специалисту."

    if category == "other":
        log_event(category, "refused")
        return "Я отвечаю только на вопросы по кибербезопасности. Попробуй переформулировать вопрос."

    knowledge_base = load_knowledge_base()

    answer = find_answer(user_message, knowledge_base)

    if answer is not None:
        log_event(category, "answered")
        return answer
   
    ai_answer = get_ai_answer(user_message)

    if ai_answer and ai_answer.strip():
        log_event(category, "answered")
        return ai_answer.strip()

    # Если нейросеть недоступна или не вернула ответ
    log_event(category, "handed_to_human")
    return "Сейчас я не могу подготовить ответ. Передаю обращение специалисту."

if __name__ == "__main__":
    message = input("Задай вопрос КиберПомощнику: ")

    response = process_message(message)

    print("КиберПомощник:", response)