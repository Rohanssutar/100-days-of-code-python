# Version 1
import random

rock = '''    
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissor = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock, paper, scissor]

user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
if 0 <= user_choice <= 2:
    print(game_images[user_choice])

computer_choice = random.randint(0, 2)
print(f"Computer chose: \n{game_images[computer_choice]}")

if user_choice >= 3 or user_choice < 0:
    print("Enter valid input.")
elif user_choice == 0 and computer_choice == 2:
    print("You win!")
elif computer_choice == 0 and user_choice == 2:
    print("You lose!")
elif computer_choice > user_choice:
    print("You lose!")
elif user_choice > computer_choice:
    print("You win!")
elif user_choice == computer_choice:
    print("It's a draw!")


# Version 2
import random

rock = '''    
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = {
    "rock": rock,
    "paper": paper,
    "scissors": scissors
}

user_choice = input("What do you choose? (rock/paper/scissors): ").strip().lower()
game_choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(game_choices)

print(f"You chose: {game_images[user_choice]}")
print(f"Computer chose: {game_images[computer_choice]}")

if user_choice == computer_choice:
    print("It's a draw!")
elif(
    (user_choice == "rock" and computer_choice == "scissors") or 
    (user_choice == "paper" and computer_choice == "rock") or 
    (user_choice == "scissors" and computer_choice == "paper")
    ):
    print("You won!")

elif(
    (user_choice == "scissors" and computer_choice == "rock") or 
    (user_choice == "rock" and computer_choice == "paper") or 
    (user_choice == "paper" and computer_choice == "scissors")
    ):
    print("You lose!")
