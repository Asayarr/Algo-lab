import sys
input = lambda: sys.stdin.readline().strip()
from functools import lru_cache


def main():
    r = int(input())
    a = []
    for _ in range(r):
        a.append(list(map(int, input().split())))
        
    @lru_cache(maxsize=None)
    def dfs(i, j):
        if i == r - 1:
            return a[i][j]
        return a[i][j] + max(dfs(i + 1, j), dfs(i + 1, j + 1))

    print(dfs(0, 0))

main()
            

    
