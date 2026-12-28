rem = 0
cnt = 0
for i in range(1, 2027):
    for ch in str(i):
        rem = (rem * 10 + int(ch)) % 26
    if rem == 0:
        cnt += 1
print(cnt)