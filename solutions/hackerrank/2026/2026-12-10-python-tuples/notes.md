# Tuples 

[https://www.hackerrank.com/challenges/python-tuples/problem](https://www.hackerrank.com/challenges/python-tuples/problem) · Easy

Python 3 changed tuple hashing, so `hash(t)` won't match HackerRank's expected Python 2 output anymore. Reimplemented the old CPython 64-bit tuple hash directly: fold each element into `x` with a growing multiplier, then add `97531` at the end.

`Time: O(n), Space: O(1)` inside `tuple_hash` (plus `O(n)` to hold the input tuple).

Gotcha: Python ints don't overflow, so every intermediate step needs `& ((1 << 64) - 1)`, the final value has to be converted back to signed 64-bit, and `-1` maps to `-2` since CPython reserves `-1` as a hash error sentinel.
