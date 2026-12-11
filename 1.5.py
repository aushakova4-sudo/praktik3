N = int(input("Введите N: "))
for i in range(1, N + 1):
    v = i * i * i
    if v > N:
        break
    print( v, end=" ")