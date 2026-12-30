# Designer Door Mat (https://www.hackerrank.com/challenges/designer-door-mat/problem)

n, m = map(int, input().split())

top = [(".|." * (2 * i + 1)).center(m, "-") for i in range(n // 2)]
middle = ["WELCOME".center(m, "-")]

print("\n".join(top + middle + top[::-1]))
