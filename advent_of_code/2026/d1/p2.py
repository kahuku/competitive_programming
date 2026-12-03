from sys import stdin
from collections import Counter
from math import prod

counts = Counter(map(int, stdin.read().split()))
print(prod([k for k, _ in counts.most_common()[-3:]]))