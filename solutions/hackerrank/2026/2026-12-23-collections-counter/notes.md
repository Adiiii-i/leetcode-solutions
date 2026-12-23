# collections.Counter()

[https://www.hackerrank.com/challenges/collections-counter/problem](https://www.hackerrank.com/challenges/collections-counter/problem) · Easy

Use `collections.Counter` to build a frequency map of available shoe sizes, then handle each customer in `O(1)` by checking `inventory[size] > 0`, adding the price, and decrementing the count.

Nice `Counter` perk here: missing keys return `0` instead of raising `KeyError`, so `inventory[size] > 0` works directly without `.get()` or `in` checks (just make sure both inventory and query sizes are cast to `int` so the keys match).

`Time: O(N + M)` (N shoes in stock, M customers), `Space: O(N)` for the counter.
