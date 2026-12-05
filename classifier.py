def classify_message(message):
    text = message.lower()

    threat_words = [
        "взломали",
        "взлом",
        "украли аккаунт",
        "украли деньги",
        "вирус",
        "мошенник",
        "мошенники",
        "утечка",
        "фишинг",
        "украли"
    ]

    complaint_words = [
        "жалоба",
        "неправильно ответил",
        "плохой ответ",
        "не работает",
        "ошибка",
        "недоволен",
        "не помог",
        "не помогло",
        "не получается",
        "не получилось"
    ]

    question_words = [
        "как",
        "что делать",
        "можно ли",
        "как распознать",
        "как защитить",
        "почему"
    ]

    if any(word in text for word in threat_words):
        return "threat"

    if any(word in text for word in complaint_words):
        return "complaint"

    if any(word in text for word in question_words):
        return "question"

    return "other"
if __name__ == "__main__":
    while True:
        message = input("Введи сообщение: ")

        if message.lower() == "выход":
            break

        category = classify_message(message)
        print("Категория:", category)