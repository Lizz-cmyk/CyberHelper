from agent import process_message


def main():
    print("Привет! Я КиберПомощник.")
    print("Задай вопрос по кибербезопасности.")
    print("Для выхода напиши 'выход'.")

    while True:
        user_message = input("\nТы: ")

        if user_message.lower() == "выход":
            print("КиберПомощник: До свидания!")
            break

        if not user_message.strip():
            print("КиберПомощник: Напиши, пожалуйста, вопрос.")
            continue

        response = process_message(user_message)

        print("КиберПомощник:", response)


if __name__ == "__main__":
    main()