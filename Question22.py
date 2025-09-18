# Question: itertools.product()
# link : https://www.hackerrank.com/challenges/itertools-product/problem?isFullScreen=true
#Answer:
from itertools import product

A = list(map(int, input().split()))
B = list(map(int, input().split()))

result = list(product(A, B))
print(*result)