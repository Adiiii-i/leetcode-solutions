# Print Function

[https://www.hackerrank.com/challenges/python-print/problem](https://www.hackerrank.com/challenges/python-print/problem) · Easy

Unpack `range(1, n + 1)` directly into `print()` with `sep=''` so all numbers print back-to-back without spaces or manual string conversion.
Watch out for `range` being exclusive on the upper bound—use `n + 1` so `n` isn't cut off.
`*range(...)` passes all `n` integers as positional arguments on the call stack, so for huge `n` a simple `for` loop with `end=''` avoids that overhead.
`Time: O(n), Space: O(n)` (from argument unpacking; `O(1)` auxiliary with a loop).
