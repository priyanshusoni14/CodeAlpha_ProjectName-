import random

words = ["apple", "python", "intern", "mobile", "coding"]
word = random.choice(words)

used = []
chances = 6

print("Hangman Game Started")

while chances > 0:
    output = ""
    for ch in word:
        if ch in used:
            output += ch
        else:
            output += "_"

    print("Word:", output)

    if output == word:
        print("You won!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in used:
        print("Already guessed")
        continue

    used.append(guess)

    if guess not in word:
        chances -= 1
        print("Wrong guess, chances left:", chances)

if chances == 0:
    print("You lost! Word was:", word)
