N = int(input())
for i in range(2, N + 1):
    simple = True
    for divisor in range(2, int(i ** 0.5) + 1):
        if i % divisor == 0:
            simple = False
            break
    if simple:
        print(i)