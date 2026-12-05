from knowledge_base import load_knowledge_base, find_answer
from classifier import classify_message


def process_message(user_message):
    category = classify_message(user_message)

    if category == "threat":
        return "Похоже, ты столкнулся с угрозой. Передаю обращение специалисту."

    if category == "complaint":
        return "Извини за неудобства. Передаю твою жалобу специалисту."

    if category == "other":
        return "Я отвечаю только на вопросы по кибербезопасности. Попробуй переформулировать вопрос."

    knowledge_base = load_knowledge_base()

    answer = find_answer(user_message, knowledge_base)

    if answer is not None:
        return answer

    return "Я пока не знаю ответа на этот вопрос. Обратись к специалисту."


if __name__ == "__main__":
    message = input("Задай вопрос КиберПомощнику: ")

    response = process_message(message)

    print("КиберПомощник:", response)