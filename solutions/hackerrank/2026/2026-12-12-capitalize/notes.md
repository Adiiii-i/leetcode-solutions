# Capitalize!

[https://www.hackerrank.com/challenges/capitalize/problem](https://www.hackerrank.com/challenges/capitalize/problem) · Easy

Split on literal `' '` so spacing stays intact, call `capitalize()` on each chunk, then join back with `' '`.

`Time: O(n), Space: O(n)` where `n` is the length of `s` (for the split list and the new string).

Gotcha: avoid bare `s.split()` and `s.title()`. Bare `split()` collapses multiple spaces, and `title()` turns something like `"12abc"` into `"12Abc"` instead of leaving it alone.
