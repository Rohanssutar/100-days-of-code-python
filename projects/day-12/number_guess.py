import os
import subprocess
import random
from ascii_art import logo

ATTEMPTS = {"easy": 10, "hard": 5}


def clear_terminal():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


def choose_difficulty():
    while True:
        level = input("Choose a difficulty. Type 'easy' or 'hard': ").strip().lower()
        if level in ATTEMPTS:
            return ATTEMPTS[level]
        print("Invalid difficulty level. Please choose 'easy' or 'hard'.")


def get_guess():
    while True:
        try:
            guess = int(input("Make a guess: "))

            if 1 <= guess <= 100:
                return guess
            print("Invalid Input. Guess number between 1 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def ask_to_play_again():
    while True:
        play_again = (
            input("Do you want to play again? Type 'y' for yes and 'n' for no: ")
            .strip()
            .lower()
        )
        if play_again == "y":
            return True
        elif play_again == "n":
            return False
        
        print("Invalid input. Type 'y' or 'n'. ")


def play():
    print(logo)
    print(
        "Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100."
    )

    secret_number = random.randint(1, 100)
    attempts = choose_difficulty()

    while attempts > 0:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess = get_guess()

        if guess == secret_number:
            print(f"You got it! The answer was {secret_number}.")
            return

        if guess < secret_number:
            print("Too low.\nGuess again.")
        else:
            print("Too high.\nGuess again.")
        attempts -= 1
    print(f"You've run out of guesses. The number was {secret_number}.")


while True:
    play()

    if not ask_to_play_again():
        print("Thanks for playing! Adios👋")
        break

    clear_terminal()
