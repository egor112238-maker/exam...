import random


def play_rps():
    options = ["камень", "ножницы", "бумага"]

    print("--- Добро пожаловать в игру Камень, Ножницы, Бумага! ---")

    while True:
        user_choice = input("\nВведите ваш выбор (камень, ножницы, бумага): ").lower()

        if user_choice not in options:
            print("Ой, кажется, вы ошиблись в слове. Попробуйте еще раз.")
            continue

        computer_choice = random.choice(options)
        print(f"Компьютер выбрал: {computer_choice}")

        if user_choice == computer_choice:
            print("Ничья!")
        elif (user_choice == "камень" and computer_choice == "ножницы") or \
                (user_choice == "ножницы" and computer_choice == "бумага") or \
                (user_choice == "бумага" and computer_choice == "камень"):
            print("Вы победили! 🎉")
        else:
            print("Вы проиграли. Повезет в следующий раз!")

        play_again = input("\nХотите сыграть еще раз? (да/нет): ").lower()
        if play_again != "да":
            print("Спасибо за игру! До свидания.")
            break

if __name__ == "__main__":
    play_rps()