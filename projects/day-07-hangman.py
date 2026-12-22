import random

words = ["apple","banana","kiwi","mango","pineapple"]
random_word = random.choice(words)
lives = 6
display = ["_" for ch in random_word]

print("Welcome to Hangman!\n")

while lives > 0 and "_" in display:
    print(f"Word to guess: {' '.join(display)}")
    print(f"Lives remaining: {lives}")

    user = input("Guess a letter: ").strip().lower()
    
    if user in random_word:
        for idx, letter in enumerate(random_word):
            if letter == user and display[idx] == "_":        
                display[idx] = user
                break
    else:
        lives -= 1

if "_" not in display:
    print(f"Congratulations! You've guessed the word: {random_word}")
else:
    print(f"Game over! The word was: {random_word}")
