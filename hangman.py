import random

words = ["apple", "tiger", "chair", "plant", "house"]

secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

while wrong_guesses < max_guesses:

    display_word = []

    for letter in secret_word:
        if letter in guessed_letters:
            display_word.append(letter)
        else:
            display_word.append("_")

    print("\nWord:", " ".join(display_word))
    print("Wrong guesses:", wrong_guesses)

    if "_" not in display_word:
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter!")
    elif guess in guessed_letters:
        print("You already guessed that letter!")
    elif guess in secret_word:
        print("Correct guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        guessed_letters.append(guess)
        wrong_guesses += 1

if "_" not in display_word:
    print("\nCongratulations! You won!")
    print("The word was:", secret_word)
else:
    print("\nGame Over!")
    print("The word was:", secret_word)