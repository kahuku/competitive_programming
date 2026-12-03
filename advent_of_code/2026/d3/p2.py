def orig():
    from sys import stdin

    def valid(x, m, n):
        return 0 <= x[0] < m and 0 <= x[1] < n

    def validC(a, b, c, d, lg, lg2):
        return valid(a, lg, lg2) and valid(b, lg, lg2) and valid(c, lg, lg2) and valid(d, lg, lg2)

    def isSquare(g, a, b, c, d):
        lg = len(g)
        lg2 = len(g[0])
        if validC(a, b, c, d, lg, lg2):
            if g[a[0]][a[1]] == g[b[0]][b[1]] == g[c[0]][c[1]] == g[d[0]][d[1]] == '#':
                return True   
        return False

    def coords(r, c, x, q):
        a = [r, c + q]
        s = [r + q, c + x]
        t = [r + x - q, c]
        u = [r + x, c + x - q]
        return [a, s, t, u]

    def count(g, r, c):
        rm = len(g)
        cm = len(g[rm - 1])
        m = min(rm, cm)
        ln = 0
        for x in range(1, m):
            for q in range(x):
                a, s, t, u = coords(r, c, x, q)
                if isSquare(g, a, s, t, u):
                    ln += 1
        return ln

    n = 0
    grid = [line.strip() for line in stdin.readlines()]
    for r in range(len(grid)):
        for c in range(len(grid[r])):
                n += count(grid, r, c)
    print(n)

def testOnlyTrees():
    from itertools import combinations
    g = open(0).read().split()
    trees = [(r, c) for r, row in enumerate(g) for c, x in enumerate(row) if x == '#'] # get list of all the tree coordinates
    lookup = set(trees)
    n = 0
    for (r1, c1), (r2, c2) in combinations(trees, 2):
        rowAdj = r2 - r1
        colAdj = c2 - c1
        if colAdj > 0:
            n += (r1 + colAdj, c1 - rowAdj) in lookup and (r2 + colAdj, c2 - rowAdj) in lookup #(a, b) edge vector rotated by 90 degrees is (b, -a)
    print(n)

if __name__ == "__main__":
    #orig()
    testOnlyTrees()
    # there is cooler way to do this with a bitboard