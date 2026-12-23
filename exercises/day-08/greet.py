# Exercise 1
name = input("What is your name? ")

def greet(name):
    print(f"Good morning, {name}!")
    print(f"Let's start with Day 08 of 100 Days of Python!")
    print(f"You got this!")

greet(name)

# Exercise 2
name = input("What's your name? ")
location = input("Where do you live? ")

def greet_with(name, location):
    print(f"Good morning, {name}!")
    print(f"What is it like in {location}? Hope everything is going well!")
    print(f"Let's start with Day 08 of 100 Days of Python!")
    print(f"You got this!")

greet_with(location=location, name= name)