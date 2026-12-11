X = int(input("Введите целое число X:"))
summa = 0
for i in range(1, X+1):
    summa = summa + i
print("Сумма первых", X, "натуральных чисел равна", summa)