# Question: Lists
# link : https://www.hackerrank.com/challenges/python-lists/problem?isFullScreen=true
#Answer:
if __name__ == '__main__':
    N = int(input())
    my_list = []

    for _ in range(N):
        cmd = input().strip().split()
        command = cmd[0]
        args = cmd[1:]

        if command == 'insert':
            my_list.insert(int(args[0]), int(args[1]))
        elif command == 'print':
            print(my_list)
        elif command == 'remove':
            my_list.remove(int(args[0]))
        elif command == 'append':
            my_list.append(int(args[0]))
        elif command == 'sort':
            my_list.sort()
        elif command == 'pop':
            my_list.pop()
        elif command == 'reverse':
            my_list.reverse()
