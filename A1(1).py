# Prime numbers
def is_prime(n):
    if n <= 1:
        return False
    elif n == 2:
        return True
    elif n % 2 == 0: 
        return False
    for i in range(3, n):
        if n % i == 0:
            return False
    return True

num = int(input())

for i in range(2, num): 
    if is_prime(i):
        print(i)