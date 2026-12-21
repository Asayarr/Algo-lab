import sys
input = lambda: sys.stdin.readline().strip()

n, m = map(int, input().split())
arr = []
for i in range(n):
    arr.append(list(map(str, input().split())))
    if arr[i][0] == "0":
        arr[i][0] = 0
    else:
        arr[i][0] = 1

index = 0
for _ in range(m):
    a, s = map(int, input().split())
    if(arr[index][0] == a):
        index = (index + n - s) % n
    else:
        index = (index + n + s) % n

print(arr[index][1])