# Question: Designer Door Mat
# link : https://www.hackerrank.com/challenges/designer-door-mat/problem?isFullScreen=true
#Answer:
def print_door_mat(n, m):
    pattern = []
    
    for i in range(1, n, 2):
        design = (".|." * i).center(m, "-")
        pattern.append(design)
    
    pattern.append("WELCOME".center(m, "-"))

    for i in range(n-2, 0, -2):
        design = (".|." * i).center(m, "-")
        pattern.append(design)

    print("\n".join(pattern))

n, m = map(int, input().split())  
print_door_mat(n, m)