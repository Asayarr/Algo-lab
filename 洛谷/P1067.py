import sys
input = lambda: sys. stdin.readline().strip()

n = int(input())
a = list(map(int, input().split()))
out = []
first = True
for i in range(n):
    if a[i] != 0:

        if a[i] < 0:
            out.append("-")
        elif not first and a[i] > 0:
            out.append("+")

        if abs(a[i]) != 1:
            out.append(str(abs(a[i])))
        out.append("x")
        if(n-i) > 1:
            out.append("^")
            out.append(str(n-i))

        first = False

if(a[n] != 0):
    if not first:
        if a[n] > 0:
            out.append("+")
    out.append(str(a[n]))

if out:
    sys.stdout.write(''.join(out) + '\n')
else:
    print(0)
