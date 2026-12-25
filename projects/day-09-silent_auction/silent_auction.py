import os
import subprocess
from ascii_art import logo

print(logo)


def clear_terminal():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


def find_highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""

    for name, bid in bidding_record.items():
        if bid > highest_bid:
            highest_bid = bid
            winner = name

    print(f"The winner is {winner} with a bid of ${highest_bid}.")


print("Welcome to the secret auction program.")

name_to_bid = {}

while True:
    name = input("What is your name?: ")
    bid = int(input("What's your bid?: $"))
    name_to_bid[name] = bid
    other_bidders = (
        input("Are there any other bidders? Type 'yes' or 'no'.\n").strip().lower()
    )

    if other_bidders == "no":
        clear_terminal()
        find_highest_bidder(name_to_bid)
        break

    if other_bidders == "yes":
        clear_terminal()
        continue

    print("Please enter 'yes' or 'no'.")
