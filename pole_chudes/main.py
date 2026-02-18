from game import PoleChudes
import random

words = ["PYTHON", "JAVA", "PROGRAMMING", "TDD", "GITHUB"]
word = random.choice(words) 
game = PoleChudes(word)

print("Добро пожаловать в игру 'Поле чудес'!")

while not game.is_won() and not game.is_lost():
    print(f"\nСлово: {game.get_masked_word()}\nОсталось попыток: {game.attempts_left}")
    letter = input("Введите букву: ").strip()
    if not letter:
        continue
    if game.guess_letter(letter):
        print("Верно!")
    else:
        print("Неверно!")

if game.is_won():
    print(f"\nПоздравляем! Вы угадали слово: {game.word}")
else:
    print(f"\nВы проиграли. Загаданное слово было: {game.word}")

