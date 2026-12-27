def format_name(first_name, last_name):
    if first_name == "" or last_name == "":
        return "You didn't provide valid inputs."
    
    return f"{first_name.title()} {last_name.title()}"

first_name = input("What's your first name? ")
last_name = input("What's your last name? ")
print(format_name(first_name, last_name))

