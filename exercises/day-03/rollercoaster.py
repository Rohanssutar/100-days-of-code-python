height = int(input("What is your height? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster.")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
        print("Your ticket price is $5")
    elif age <= 18:
        bill = 7
        print("Your ticket price is $7")
    elif 45 <= age <= 55:
        print("Have a free ride!")
    else:
        bill = 12
        print("Your ticket price is $12")
    
    wants_photo = input("Do you want to have a photo take? (y/n) ")
    if wants_photo == "y":
        bill += 3

    print(f"Your total bill is ${bill}")
    
else:
    print("Sorry you need to grow taller before you can ride.")