import sys
from functools import lru_cache
input = lambda: sys.stdin.readline().strip()
def main():
    n = int(input())
    a = list(map(int, input().split()))

    s = [0] * (n + 1)
    for i in range(n):
        s[i + 1] = s[i] + a[i]

    def S(l, r):
     return s[r + 1] - s[l]

    @lru_cache(maxsize=None)
    def dfs(l, r):
        if l == r:
          return 0
        best = float('inf')
        for k in range(l, r):
            best = min(best, dfs(l, k) + dfs(k + 1, r))
        return best + S(l,r)

    print(dfs(0, n - 1))    

main()