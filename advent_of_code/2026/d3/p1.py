def orig():
    from sys import stdin

    def isSquare(g, r, c, x):
        r2 = r + x
        c2 = c + x
        if g[r][c] == g[r2][c] == g[r][c2] == g[r2][c2] == '#':
            return True
        else:
            return False

    def count(g, r, c):
        rm = len(g)
        cm = len(g[rm - 1])
        m = min(rm - r, cm - c)
        ln = 0
        for x in range(1, m):
            if isSquare(g, r, c, x):
                ln += 1
        return ln

    n = 0
    grid = [line.strip() for line in stdin.readlines()]
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == '#':
                n += count(grid, r, c)
    print(n)

def orig2():
    g = open(0).read().split() #opens stdin
    print(sum('#' == g[r][c] == g[r + x][c] == g[r][c + x] == g[r + x][c + x] for r, row in enumerate(g) for c in range(len(row)) for x in range(1, min(len(g) - r, len(g[0]) - c))))

def betterAlgo():
    from itertools import combinations
    g = open(0).read().split()
    n = 0
    for r, row in enumerate(g):
        trees = [i for i in range(len(row)) if row[i] == '#']
        for a, b in combinations(trees, 2):
            r2 = r + b - a
            if r2 < len(g):
                n += g[r2][a] == g[r2][b] == '#'
    print(n)

if __name__ == "__main__":
    #orig()
    orig2()
    # betterAlgo()