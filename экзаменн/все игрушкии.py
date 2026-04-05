import random

def hangman():
    words = ['питон', 'программист', 'компьютер', 'алгоритм']
    word = random.choice(words)
    guessed_letters = []
    attempts = 6
    print("\n--- Игра Виселица ---")
    while attempts > 0:
        display_word = "".join([l if l in guessed_letters else "_" for l in word])
        print(f"\nСлово: {display_word} | Попыток: {attempts}")
        if "_" not in display_word:
            print("Победа! 🎉")
            break
        guess = input("Буква: ").lower()
        if guess in word:
            guessed_letters.append(guess)
        else:
            attempts -= 1
            print("Нет такой буквы.")
    if attempts == 0: print(f"Проигрыш! Было слово: {word}")

def guess_number():
    number = random.randint(1, 100)
    print("\n--- Угадай число (1-100) ---")
    while True:
        guess = int(input("Твой вариант: "))
        if guess < number:
            print("Больше!")
        elif guess > number:
            print("Меньше!")
        else:
            print("Угадал!")
            break

def quiz():
    questions = [
        {"q": "Столица Франции?", "a": "Париж"},
        {"q": "2 + 2 * 2 = ?", "a": "6"}
    ]
    score = 0
    for item in questions:
        ans = input(f"{item['q']} ")
        if ans.lower() == item['a'].lower():
            score += 1
            print("Верно!")
    print(f"Итог: {score}/{len(questions)}")

def snake():
    print("\n--- Логика Змейки ---")
    pos = [2, 2]
    print(f"Змейка на позиции {pos}. Нажми WASD для движения.")
    move = input("Куда идем? ").lower()
    print(f"Змейка передвинулась! Новая позиция: {move}")

def mad_libs():
    adj = input("Прилагательное: ")
    noun = input("Существительное: ")
    print(f"Сегодня был очень {adj} день, потому что я нашел {noun}!")

def main():
    while True:
        print("\nВыберите игру:")
        print("1. Виселица | 2. Число | 3. Викторина | 4. Змейка | 5. Mad Libs | 0. Выход")
        choice = input("Номер: ")

        if choice == "1":
            hangman()
        elif choice == "2":
            guess_number()
        elif choice == "3":
            quiz()
        elif choice == "4":
            snake()
        elif choice == "5":
            mad_libs()
        elif choice == "0":
            break
        else:
            print("Нет такого пункта.")

if __name__ == "__main__":
    main()