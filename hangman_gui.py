import tkinter as tk
import random

words = [
    "APPLE", "MANGO", "BANANA", "ORANGE", "GRAPES",
    "PAPAYA", "CHERRY", "PINEAPPLE", "LEMON", "GUAVA",
    "TIGER", "LION", "ELEPHANT", "MONKEY", "RABBIT",
    "GIRAFFE", "ZEBRA", "DOLPHIN", "KANGAROO", "PANDA",
    "INDIA", "JAPAN", "CANADA", "BRAZIL", "FRANCE",
    "GERMANY", "AUSTRALIA", "NEPAL", "CHINA", "ITALY",
    "PYTHON", "LAPTOP", "KEYBOARD", "INTERNET", "ROBOT",
    "COMPUTER", "MOBILE", "SOFTWARE", "CODING", "WEBSITE",
    "CHAIR", "TABLE", "BOTTLE", "WINDOW", "PENCIL",
    "SCHOOL", "GARDEN", "FLOWER", "CAMERA", "MIRROR"
]

secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0

root = tk.Tk()
root.title("Hangman Game")
root.geometry("500x650")
root.configure(bg="#252B48")

title = tk.Label(
    root,
    text="🎮 HANGMAN GAME",
    font=("Arial", 24, "bold"),
    bg="#252B48",
    fg="#FFD166"
)
title.pack(pady=12)

word_label = tk.Label(
    root,
    text=" ".join("_" for _ in secret_word),
    font=("Arial", 25, "bold"),
    bg="#252B48",
    fg="white"
)
word_label.pack(pady=10)

status_label = tk.Label(
    root,
    text="Wrong guesses: 0 / 6",
    font=("Arial", 14),
    bg="#252B48",
    fg="#06D6A0"
)
status_label.pack(pady=5)

canvas = tk.Canvas(
    root,
    width=250,
    height=180,
    bg="#252B48",
    highlightthickness=0
)
canvas.pack(pady=5)

message_label = tk.Label(
    root,
    text="Choose a letter!",
    font=("Arial", 14),
    bg="#252B48",
    fg="white"
)
message_label.pack(pady=5)


# Draw Hangman
def draw_hangman():
    canvas.delete("all")

    # Gallows
    canvas.create_line(30, 165, 150, 165, fill="white", width=4)
    canvas.create_line(60, 165, 60, 15, fill="white", width=4)
    canvas.create_line(60, 15, 140, 15, fill="white", width=4)
    canvas.create_line(140, 15, 140, 35, fill="white", width=3)

    # Body parts
    if wrong_guesses >= 1:
        canvas.create_oval(
            120, 35, 160, 75,
            outline="#FFD166", width=3
        )

    if wrong_guesses >= 2:
        canvas.create_line(
            140, 75, 140, 120,
            fill="#FFD166", width=3
        )

    if wrong_guesses >= 3:
        canvas.create_line(
            140, 85, 115, 105,
            fill="#FFD166", width=3
        )

    if wrong_guesses >= 4:
        canvas.create_line(
            140, 85, 165, 105,
            fill="#FFD166", width=3
        )

    if wrong_guesses >= 5:
        canvas.create_line(
            140, 120, 115, 150,
            fill="#FFD166", width=3
        )

    if wrong_guesses >= 6:
        canvas.create_line(
            140, 120, 165, 150,
            fill="#FFD166", width=3
        )


letter_buttons = []


def disable_buttons():
    for button in letter_buttons:
        button.config(state="disabled")


# Check guessed letter
def update_game(letter):
    global wrong_guesses

    if letter in guessed_letters:
        return

    guessed_letters.append(letter)

    if letter not in secret_word:
        wrong_guesses += 1
        draw_hangman()

    display = " ".join(
        char if char in guessed_letters else "_"
        for char in secret_word
    )

    word_label.config(text=display)

    status_label.config(
        text=f"Wrong guesses: {wrong_guesses} / 6"
    )

    if "_" not in display:
        message_label.config(
            text="🏆 YOU WON!",
            fg="#06D6A0"
        )
        disable_buttons()

    elif wrong_guesses >= 6:
        word_label.config(text=" ".join(secret_word))
        message_label.config(
            text="GAME OVER!",
            fg="#FF6B6B"
        )
        disable_buttons()


# Alphabet buttons
button_frame = tk.Frame(root, bg="#252B48")
button_frame.pack(pady=10)

for i, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    button = tk.Button(
        button_frame,
        text=letter,
        width=3,
        font=("Arial", 11, "bold"),
        bg="#6C63FF",
        fg="white",
        command=lambda ch=letter: update_game(ch)
    )

    button.grid(
        row=i // 7,
        column=i % 7,
        padx=3,
        pady=4
    )

    letter_buttons.append(button)


# Restart game
def restart_game():
    global secret_word, guessed_letters, wrong_guesses

    secret_word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0

    draw_hangman()

    word_label.config(
        text=" ".join("_" for _ in secret_word)
    )

    status_label.config(text="Wrong guesses: 0 / 6")
    message_label.config(
        text="Choose a letter!",
        fg="white"
    )

    for button in letter_buttons:
        button.config(state="normal")


restart_button = tk.Button(
    root,
    text="🔄 PLAY AGAIN",
    font=("Arial", 14, "bold"),
    bg="#FFD166",
    fg="#252B48",
    command=restart_game
)
restart_button.pack(pady=10)


# Initial drawing
draw_hangman()

root.mainloop()