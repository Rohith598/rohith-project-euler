def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

total = 0
for n in range(2, 2_000_000):
    if is_prime(n):
        total += n

print(total)
