N = int(input())
summ = 0
for x in range(0, N + 1):
    for y in range(x, N + 1):
        summ = summ + x + y
print(summ)