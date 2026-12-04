from itertools import accumulate
m = (int(l[1:]) * (-1 if l[0] == 'L' else 1) for l in open(0).readlines())
po = accumulate(m, initial=50)
print(sum(not p % 100 for p in po))