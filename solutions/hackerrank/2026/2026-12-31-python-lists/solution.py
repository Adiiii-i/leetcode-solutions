# Lists (https://www.hackerrank.com/challenges/python-lists/problem)

if __name__ == '__main__':
    N = int(input())
    lst = []
    for _ in range(N):
        cmd, *args = input().split()
        if cmd == 'print':
            print(lst)
        else:
            getattr(lst, cmd)(*map(int, args))
