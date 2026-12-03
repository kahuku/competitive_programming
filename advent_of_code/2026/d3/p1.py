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