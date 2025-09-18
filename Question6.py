# Question: Write a function
#  link : https://www.hackerrank.com/challenges/write-a-function/problem?isFullScreen=true
#Answer:
def is_leap(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False