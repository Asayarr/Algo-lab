import sys
input = lambda:sys.stdin.readline().strip()

n = int(input())
carpets = []
for _ in range(1, n+1):
    a, b, g, k = map(int, input().split())
    carpets.append([a, b, g, k])

x, y = map(int, input().split())
flag = True
for i in range(len(carpets)-1, -1, -1):
    if (carpets[i][0] <= x <= carpets[i][0] + carpets[i][2]) and (carpets[i][1] <= y <= carpets[i][1] + carpets[i][3]) and flag:
        print(i + 1)
        flag = False

if flag:
    print(-1)
