N = int(input())
for i in range(2, N + 1):
    summa = 0
    for j in range(1, i // 2 + 1):
        if i % j == 0:
            summa = summa + j
    if summa == i:
        print(i)