# Nested Lists (https://www.hackerrank.com/challenges/nested-list/problem)

if __name__ == '__main__':
    students = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])

    second_lowest = sorted({score for _, score in students})[1]
    for name in sorted(name for name, score in students if score == second_lowest):
        print(name)
