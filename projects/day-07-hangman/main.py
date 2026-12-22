import random
from hangman_art import stages, logo
from hangman_words import word_list

print(logo)
lives = 6
chosen_word = random.choice(word_list)

placeholder = ""
for position in range(len(chosen_word)):
    placeholder += "_" 
print(f"Word to guess: {placeholder}")

game_over = False
correct_letters = []

while not game_over:
    print(f"******************{lives}/6 LIVES LEFT******************")

    guess = input("Guess a letter: ")

    if guess in correct_letters:
        print(f"You have already guessed the letter '{guess}'. Try again.")

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    
    print(display)
    
    if guess not in chosen_word:
        print(f"Letter '{guess}' is not in chosen_word. You lose a life.")
        lives -= 1
        if lives == 0:
            game_over = True
            print(f"***************YOU LOSE!, the word was {chosen_word}.****************")
    
    if "_" not in display:
        game_over = True
        print(f"***************Congratulations, YOU WON!.****************")
    print(stages[6-lives])