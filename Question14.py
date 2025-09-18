# Question: String Split and Join
# link : https://www.hackerrank.com/challenges/python-string-split-and-join/problem?isFullScreen=true
#Answer:
def split_and_join(line):
    return "-".join(line.split())

line = input()
print(split_and_join(line))
