# Array Manipulation

[https://www.hackerrank.com/challenges/crush/problem](https://www.hackerrank.com/challenges/crush/problem) · Hard

Instead of adding `k` to every element in `[a, b]`, I used a difference array so each range update is just two writes: `+k` at `a` and `-k` at `b + 1`. A single prefix-sum sweep over `diff` reconstructs the running values and tracks the max.

Gotcha: indices are 1-based and inclusive, so `diff` needs size `n + 2` or `diff[b + 1]` goes out of bounds when `b == n`.

`Time: O(n + m), Space: O(n)` (where `m` is the number of queries).
