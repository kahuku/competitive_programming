from sys import stdin
from collections import defaultdict
import math

d = defaultdict(int)
for line in stdin.readlines():
    d[int(line)] += 1
print(math.prod([k for k, _ in sorted(d.items(), key=lambda x: x[1], reverse=True)[:3]]))