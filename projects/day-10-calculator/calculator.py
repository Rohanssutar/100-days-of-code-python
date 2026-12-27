from ascii_art import logo


def add(num1, num2):
    return num1 + num2


def subtract(num1, num2):
    return num1 - num2


def multiply(num1, num2):
    return num1 * num2


def divide(num1, num2):
    if num2 == 0:
        return "Cannot divide by zero"
    return num1 / num2


operations = {"+": add, "-": subtract, "*": multiply, "/": divide}


def calculator():
    print(logo)
    num1 = float(input("What's your first number?: "))

    while True:
        symbol = input("Pick an operation(+, -, *, /) or 'q' to quit: ").strip()
        if symbol.lower() == "q":
            print("See you next time!👋")
            break
        if symbol not in operations:
            print("Please pick a symbol from (+, -, *, /) or 'q' to quit")
            continue

        num2 = float(input("What's your next number?: "))

        # ("+" -> add(num1, num2))
        result = operations[symbol](num1, num2)
        print(f"Result: {num1} {symbol} {num2} = {result}")

        choice = input(
            f"\nType 'y' to continue calculating with {result} or type 'n' to start a new calculation or 'q' to quit calculator: "
        )
        if choice == "y":
            num1 = result
        elif choice == "n":
            num1 = float(input("What's your first number?: "))
        else:
            print("Good Job! See you to next time👋")
            break


calculator()
