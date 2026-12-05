from knowledge_base import load_knowledge_base, find_answer
from classifier import classify_message
from journal import log_event


def process_message(user_message):
    category = classify_message(user_message)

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
    log_event(category, "handed_to_human")
    return "Я пока не знаю ответа на этот вопрос. Обратись к специалисту."


if __name__ == "__main__":
    message = input("Задай вопрос КиберПомощнику: ")

    response = process_message(message)

    print("КиберПомощник:", response)