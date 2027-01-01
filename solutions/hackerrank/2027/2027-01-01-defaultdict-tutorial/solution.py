# DefaultDict Tutorial (https://www.hackerrank.com/challenges/defaultdict-tutorial/problem)

from collections import defaultdict


def main():
    n, m = map(int, input().split())
    indices = defaultdict(list)

    for i in range(1, n + 1):
        indices[input().strip()].append(str(i))

    for _ in range(m):
        word = input().strip()
        print(" ".join(indices[word]) if word in indices else -1)


if __name__ == "__main__":
    main()
