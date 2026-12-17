import sys
input = lambda: sys.stdin.readline().strip()

n = int(input())
a = list(map(int, input().split()))
L = [1] * n
for i in range(n):
    for j in range(i):
        if a[j] < a[i] and L[j] + 1 > L[i]:
            L[i] = L[j] + 1

R = [1] * n
for i in range(n-1, -1, -1):
    for j in range(n-1, i, -1):
        if a[j] < a[i] and R[j] + 1 > R[i]:
            R[i] = R[j] + 1

best = 0
for i in range(n):
    best = max(best, L[i] + R[i] -1)

print(n-best)