past = float(input())
t = float(input())
n = 0
while t != 0:
    if t < past:
        n += 1
    past = t
    t = float(input())
print(n)