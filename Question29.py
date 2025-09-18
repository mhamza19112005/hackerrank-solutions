# Question: Collections.namedtuple()
#  link : https://www.hackerrank.com/challenges/py-collections-namedtuple/problem?isFullScreen=true
#Answer:
from collections import namedtuple
n, fields = int(input()), input().split()
Student = namedtuple('Student', fields)
print(f"{sum(int(Student(*input().split()).MARKS) for _ in range(n)) / n:.2f}")
