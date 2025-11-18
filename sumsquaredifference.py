sum1 = sum(range(1, 101))
sum2 = sum(n*n for n in range(1, 101))

print(sum1*sum1 - sum2)