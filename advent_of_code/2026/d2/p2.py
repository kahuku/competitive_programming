from sys import stdin
from collections import Counter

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

o = stdin.readline().strip()
newO = getOrder(o)
print(getDist(newO))