# Exceptions

[https://www.hackerrank.com/challenges/exceptions/problem](https://www.hackerrank.com/challenges/exceptions/problem) · Easy

Loop `n` times, parse both inputs as ints, and run `a // b` inside a `try` block, catching `ZeroDivisionError` and `ValueError` separately.

Gotcha: Python 3's `ZeroDivisionError` says `"division by zero"`, while the problem expects `"integer division or modulo by zero"`, so I hardcoded that string instead of printing `e`. `ValueError` already matches as-is.

Time: `O(n)`, Space: `O(1)` (where `n` is the number of test cases).
