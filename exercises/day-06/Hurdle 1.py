# Reeborg's World - Hurdle 1
# Runs in the browser at reeborg.ca (not locally)

def turn_right():
    turn_left()
    turn_left()
    turn_left()
   
def jump():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
    
for _ in range(6):
    jump()

