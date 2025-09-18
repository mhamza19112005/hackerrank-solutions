# Question: collections.Counter()
# link : https://www.hackerrank.com/challenges/collections-counter/problem?isFullScreen=true
#Answer:
from collections import Counter

X = int(input()) 
shoe_sizes = list(map(int, input().split()))
shoe_inventory = Counter(shoe_sizes)

n = int(input())
earnings = 0

for _ in range(n):
    size, price = map(int, input().split())
    if shoe_inventory[size] > 0:
        earnings += price
        shoe_inventory[size] -= 1

print(earnings)
