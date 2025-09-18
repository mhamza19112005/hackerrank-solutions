# Question: itertools.permutations()
#  link : https://www.hackerrank.com/challenges/itertools-permutations/problem?isFullScreen=true
#Answer:
from itertools import permutations

s, k = input().split()
k = int(k)

perm = sorted(permutations(s, k))

for p in perm:
    print(''.join(p))
