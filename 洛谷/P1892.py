import sys
input = lambda: sys.stdin.readline().strip()

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

    def same(self, a, b):
        return self.find(a) == self.find(b)

def main():
    n = int(input())
    m = int(input())
    dsu = DSU(n + 1)
    enemy = [0] * (n + 1)
    for _ in range(m):
        r, p, q = map(str, input().split())
        p, q= int(p), int(q)
        if r == "F":
            dsu.union(p, q)
        else:
            if enemy[p]:
                dsu.union(enemy[p], q)
            else:
                enemy[p] = q
            if enemy[q]:
                dsu.union(enemy[q], p)
            else:
                enemy[q] = p         
    cnt = 0
    for i in range(1, n + 1):
       if dsu.parent[i] == i:
           cnt += 1
    print(cnt)

main()   

        
                