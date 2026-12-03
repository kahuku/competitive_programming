from sys import stdin
from collections import Counter
from itertools import pairwise

seq = 'roygbv'
seq2 = 'rvbgyo'

def getDist(s):
    l = len(seq)
    p = l
    n = 0
    first = True

    for c in s:
        i = seq.index(c)
        if first and i == 0: n = 6
        first = False
        if i <= p :
            n += l - p + i
        else:
            n += i - p
        p = i
    return n

def getOrder(o):
    nums = Counter(o)
    o2 = ''
    for c in seq2:
        o2 += c * nums[c]
    return o2

def orig():
    o = stdin.readline().strip()
    newO = getOrder(o)
    print(getDist(newO))

def simpler():
    c = Counter(input())
    n = ''.join(x * c[x] for x in 'rvbgyo')
    s = [0, *map('roygbv'.index, n)]
    print(sum((i - p - 1) % 6 + 1 for p, i in pairwise(s)))

def unreadable():
    c = Counter(input())
    print(sum((i - p - 1) % 6 + 1 for p, i in pairwise([0, *map('roygbv'.index, ''.join(x * c[x] for x in 'rvbgyo'))])))

def fast():
    s = [0, *map('roygbv'.index, sorted(input(), key='rvbgyo'.index))]
    print(sum((i - p - 1) % 6 + 1 for p, i in pairwise(s)))

def mathy():
    s = input()
    print(6 * len(s) - max(map('rvbgyo'.index, s)))

if __name__ == "__main__":
    #orig()
    #simpler()
    #unreadable
    fast()