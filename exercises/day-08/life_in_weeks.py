age = int(input("What's your age? "))

def life_in_weeks(age):
    if age <= 0:
        print("Bro, you haven't even spawned yet.😂")
    elif age > 90:
        print(f"Damn you're young, don't worry about counting your weeks!")
    else:
        remaining_weeks = ((90 - age) * 52)
        print(f"You have {remaining_weeks} weeks left. Stop procrastinating and Make them count!")

life_in_weeks(age)