best = 0
for a in range(100, 1000):
    for b in range(100, 1000):
        prod = a * b
        if str(prod) == str(prod)[::-1]:
            if prod > best:
                best = prod

print(best)
