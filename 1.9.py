N, K, R = map(int, input().split())
days = 1
L = N
while L < R:
    L = L + L*K/100
    days += 1
print(days)