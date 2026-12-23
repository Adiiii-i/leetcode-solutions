# collections.Counter() (https://www.hackerrank.com/challenges/collections-counter/problem)

from collections import Counter

_ = int(input())
inventory = Counter(map(int, input().split()))
customers = int(input())

earnings = 0
for _ in range(customers):
    size, price = map(int, input().split())
    if inventory[size] > 0:
        earnings += price
        inventory[size] -= 1

print(earnings)
