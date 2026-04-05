import random


def hangman():
    words = ['питон', 'программист', 'компьютер', 'алгоритм', 'интерфейс']
    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("\n--- Игра Виселица ---")

    while attempts > 0:
        # Отображаем слово (скрываем неугаданные буквы)
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "_"

        print(f"\nСлово: {display_word}")
        print(f"Осталось попыток: {attempts}")

        if "_" not in display_word:
            print("Поздравляю! Вы угадали слово! 🎉")
            break

        guess = input("Введите букву: ").lower()

        if guess in guessed_letters:
            print("Вы уже вводили эту букву.")
        elif guess in word:
            print("Есть такая буква!")
            guessed_letters.append(guess)
        else:
            print("Такой буквы нет.")
            attempts -= 1
            guessed_letters.append(guess)

    if attempts == 0:
        print(f"\nВы проиграли. Загаданное слово было: {word}")