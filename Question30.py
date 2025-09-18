# Question: Time Delta
#  link : https://www.hackerrank.com/challenges/python-time-delta/problem?isFullScreen=true
#Answer:
from datetime import datetime

def time_diff(t1, t2):
    fmt = "%a %d %b %Y %H:%M:%S %z"
    dt1 = datetime.strptime(t1, fmt)
    dt2 = datetime.strptime(t2, fmt)
    return int(abs((dt1 - dt2).total_seconds()))

for _ in range(int(input())):
    t1 = input()
    t2 = input()
    print(time_diff(t1, t2))
