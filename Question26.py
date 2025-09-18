# Question: DefaultDict Tutorial
# link: https://www.hackerrank.com/challenges/defaultdict-tutorial/problem
#Answer:
from collections import defaultdict

n, m = map(int, input().split())
d = defaultdict(list)

for i in range(1, n + 1):
    word = input()
    d[word].append(i)

for _ in range(m):
    word = input()
    if word in d:
        print(' '.join(map(str, d[word])))
    else:
        print(-1)
