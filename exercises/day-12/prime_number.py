def is_prime(num):
    if num <= 1:
        return False

    for n in range(2, (num*num) + 1):
        if num % n == 0:
            return False
    return True

print(is_prime(75))