import random

word_list = ["aardvark", "baboon", "camel"]

chosen_word = random.choice(word_list)
print(chosen_word)

guess = input("Guess a letter: ").strip().lower()
for ch in chosen_word:
    if guess == ch:
        print("Right")
    else:
        print("Wrong")

        