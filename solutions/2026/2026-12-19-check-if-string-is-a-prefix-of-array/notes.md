# Check If String Is a Prefix of Array

[https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/) · Easy

Just track a pointer `i` in `s` and check each `word` with `s.startswith(word, i)` instead of concatenating strings. Advance `i` by `len(word)` and return `True` the moment `i == len(s)`.

Gotcha: `s` has to end on an exact word boundary—if `s` cuts off mid-word, `startswith` returns `False`, and if `words` runs out early, the loop falls through to `False`.

`Time: O(n), Space: O(1)` where `n = len(s)`, since we bail as soon as `i` hits `len(s)` or mismatches.
