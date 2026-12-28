# # Easy Version
import random

letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','$','%','&','*','(',')','+']

password = ""

print("Welcome to the PyPassword Generator!")
letter = random.randint(0, 10)
symbol = random.randint(0, 10)
number = random.randint(0, 10)

if (letter >= 0 and symbol >= 0 and number >= 0) and (letter + symbol + number > 0):
    for _ in range(letter):
        password += random.choice(letters)
    for _ in range(symbol):
        password += random.choice(symbols)
    for _ in range(number):
        password += random.choice(numbers)
    # print(password)
    print(f"Your password is: {password}")
else:
    print("Please enter positive values")


# Hard Version
import random

letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','$','%','&','*','(',')','+']

password = []

print("Welcome to the PyPassword Generator!")
letter = int(input("How many letters would you like in your password?\n"))
symbol = int(input("How many symbols would you like?\n"))
number = int(input("How many numbers would you like?\n"))

if (letter >= 0 and symbol >= 0 and number >= 0) and (letter + symbol + number > 0):
    for l in range(letter):
        password.append(random.choice(letters))
    for s in range(symbol):
        password.append(random.choice(symbols))
    for n in range(number):
        password.append(random.choice(numbers))
    
    random.shuffle(password)
    # print(password)

    final_password = ""
    for char in password:
        final_password += char
    print(f'Your password is: {final_password}')
else:
    print("Please enter positive input value.")
