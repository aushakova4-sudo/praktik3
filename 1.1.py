n = 100
m = 0
while n <= 999:
  if n % 17 == 0:
    print(n, end=" ")
    m += 1
  n += 1
print()
print(m)