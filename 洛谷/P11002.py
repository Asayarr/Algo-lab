import sys
from datetime import datetime, timedelta
input = lambda: sys.stdin.readline().strip()

t = int(input())
for _ in range(t):
    d_str, t_str, x = map(str, input().split())
    base = datetime(1970, 1, 1, 0, 0, 0)
    time = datetime.strptime(d_str + " " + t_str, "%Y-%m-%d %H:%M:%S")
    total_sec = int((time - base).total_seconds())
    x = int(x)
    step = x * 60
    sec = (total_sec // step) * step
    ans = base + timedelta(seconds= sec)
    print(ans.strftime("%Y-%m-%d %H:%M:%S"))