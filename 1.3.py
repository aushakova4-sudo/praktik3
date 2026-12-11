while True:
    n = int(input("Введите число: "))
    square = False
    k = 1
    while k * k <= n:
        if k * k == n:
            square = True
            break
        k += 1
    if square == True:
        print(n, "— полный квадрат")
        break
    else:
        print(n, "— не полный квадрат, попробуйте ещё раз")