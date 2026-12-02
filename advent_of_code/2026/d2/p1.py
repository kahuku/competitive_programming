from sys import stdin

seq = 'roygbv'
l = len(seq)
p = l
n = 0
first = True

for c in stdin.readline().strip():
    i = seq.index(c)
    if first and i == 0: n = 6
    first = False
    if i <= p :
        n += l - p + i
    else:
        n += i - p
    p = i
print(n)