# Kth Distinct String in an Array

[https://leetcode.com/problems/kth-distinct-string-in-an-array/](https://leetcode.com/problems/kth-distinct-string-in-an-array/) · Easy

Count frequencies with `Counter`, then do a second pass over `arr` and decrement `k` each time we hit a string with count `1`.
Doing the second pass over `arr` keeps the original order explicit instead of relying on dict insertion order, and falling through to `""` handles fewer than `k` distinct strings.
Gotcha: don't try to track distincts in a single pass with a `set`—a string that looks distinct early on can appear again later.
Time: O(n), Space: O(n) for the frequency map.
