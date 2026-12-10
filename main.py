import random
import json
import os

file_path = os.path.join(os.path.dirname(__file__), "words.txt")

if not os.path.exists(file_path):
    with open(file_path, "w") as file:
        file.write("python\nelephant\nfootball\ncomputer\nlibrary\n")

with open(file_path, "r") as file:
    words = [w.strip().lower() for w in file.read().splitlines() if w.strip()]
word = random.choice(words)

guessed = []
lives = 6

def render():
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Guessed:", json.dumps(guessed))
    print("Lives:", lives)

while lives > 0:

    render()

    if all(letter in guessed for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed:
        print("You already guessed that letter!")

    elif guess in word:
        guessed.append(guess)
        print("Correct guess!")

    else:
        guessed.append(guess)
        lives -= 1
        print("Wrong guess!")

else:
    print("Game over!")
    print("The word was:", word)
