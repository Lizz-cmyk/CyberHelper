def classify_message(message):
    text = message.lower()

    threat_words = [
        "взломали", "взлом", "украли аккаунт",
        "украли деньги", "вирус",
        "утечка", "украли"
    ]

    complaint_words = [
        "жалоба", "неправильно ответил",
        "плохой ответ", "не работает", "ошибка",
        "недоволен", "не помог", "не помогло",
        "не получается", "не получилось"
    ]

    cybersecurity_words = [
        "аккаунт", "пароль", "взлом", "фишинг",
        "мошенник", "вирус", "ссылка", "данные",
        "wi-fi", "вайфай", "сайт", "сообщение",
        "код", "двухфактор", "телефон", "безопас",
        "шифр", "переписк", "голос", "видео",
        "утечка", "сеть", "приложение", "злоумышленник", "операционная система", "обновлять"
    ]

    question_words = [
        "как", "что делать", "можно ли",
        "почему", "что"
    ]

    if any(word in text for word in threat_words):
        return "threat"

    if any(word in text for word in complaint_words):
        return "complaint"

    if any(word in text for word in cybersecurity_words):
        if any(word in text for word in question_words):
            return "question"
        return "question"

    return "other"
