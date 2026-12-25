# Find a string

[https://www.hackerrank.com/challenges/find-a-string/problem](https://www.hackerrank.com/challenges/find-a-string/problem) · Easy

Slide across every valid start index (`0` to `len(string) - len(sub_string)`) and check `string.startswith(sub_string, i)`. Passing the start offset to `startswith` checks in-place instead of allocating substring slices at every step.

Don't reach for `str.count()` here—it only counts non-overlapping matches. Also need the `if not sub_string` guard so an empty pattern doesn't match every position.

`Time: O(n * m)`, `Space: O(1)` (where `n = len(string)` and `m = len(sub_string)`).
