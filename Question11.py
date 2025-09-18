# Question: Nested Lists
# link : https://www.hackerrank.com/challenges/nested-list/problem?isFullScreen=true
#Answer:
n = int(input())

students = []
for _ in range(n):
    name = input()
    score = float(input())
    students.append([name, score])

scores = sorted(set([score for name, score in students]))

second_lowest = scores[1]

second_lowest_students = [name for name, score in students if score == second_lowest]

for name in sorted(second_lowest_students):
    print(name)