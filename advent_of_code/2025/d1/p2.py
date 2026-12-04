def orig():
    p = 50
    z = 0
    for l in open(0).readlines():
        n = int(l[1:])
        le = l[0] == 'L'
        adj = (p + (-n if le else n))
        p2 = adj % 100
        z += abs(adj // 100) + (((p2 == 0) - (p == 0))if le else 0)
        p = p2
        
    print(z)

def orig2():
    p, z = 50, 0
    for l in open(0):
        sign = -1 if l[0] == 'L' else 1
        crosses, fin = divmod(sign * p % 100 + int(l[1:]), 100)
        z += crosses
        p = sign * fin % 100
    print(z)

if __name__ == "__main__":
    #orig()
    orig2()