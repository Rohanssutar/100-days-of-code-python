import random

# Option 1
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
print(random.choice(friends))

# Option 2
random_friend = random.randint(0, 4)
print(friends[random_friend])