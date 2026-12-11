winner = int(input())
t = int(input())
while t != -1:
    if t > winner:
        winner = t
    t = int(input())
print(winner)