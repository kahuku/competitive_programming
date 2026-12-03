def orig():
    seq = 'roygbv'
    l = len(seq)
    p = l
    n = 0
    first = True

    for c in input():
        i = seq.index(c)
        if first and i == 0: n = l
        first = False
        if i <= p :
            n += l - p + i
        else:
            n += i - p
        p = i
    print(n)

def orig2():
    n = p = 0
    for c in input():
        i = 'roygbv'.index(c)
        n += i - p + 6 * (i <= p)
        p = i
    print(n)

def sepParse():
    s = [0, *map('roygbv'.index, input)]
    n = 0
    for p, i in zip(s, s[1:]):
        n += i - p + 6 * (i <= p)
    print(n)

def noLoop():
    s = [0, *map('roygbv'.index, input)]
    print(sum(i - p + 6 * (i <= p) for p, i in zip(s, s[1:])))

def modul():
    p = n = 0
    for c in input():
        i = 'roygbv'.index(c)
        n += (i - p - 1) % 6 + 1 # shifts 0-5 modulo to 1-6 so same color returns 6 instead of 0
        p = i
    print(n)

def pairs():
    from itertools import pairwise
    s = [0, *map('roygbv'.index, input)]
    print(sum((i - p - 1) % 6 + 1 for p, i in pairwise(s)))

if __name__ == "__main__":
    #orig()
    #orig2()
    #sepParse()
    noLoop()
    #modul()
    #pairs()