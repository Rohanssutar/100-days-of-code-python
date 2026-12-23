def calculate_love_score(name1, name2):
    true = 0
    love = 0
    combined_named = (name1 + name2).upper()
    
    for char in combined_named:
        if char.upper() in "TRUE":
            true += 1 
    for char in combined_named:
        if char.upper() in "LOVE":
            love += 1 
    
    print(f"Your Love score is: {str(true) + str(love)}")  

calculate_love_score(name1="Tom Holland", name2="Zendaya Coleman")