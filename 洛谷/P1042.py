import sys
s = sys.stdin.read()
w = l = 0
for ch in s:
    if ch == 'E':
        print(f"{w}:{l}")
        break
    if ch == 'W':
        w += 1
    elif ch == 'L':
        l += 1
    if max(w, l) >= 11 and abs(w-l) >= 2:
        print(f"{w}:{l}")
        w = l = 0

print('')
w = l = 0
for ch in s:
    if ch == 'E':
        print(f"{w}:{l}")
        break
    if ch == 'W':
        w += 1
    elif ch == 'L':
        l += 1
    if max(w, l) >= 21 and abs(w-l) >= 2:
        print(f"{w}:{l}")
        w = l = 0        