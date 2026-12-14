# Find the Runner-Up Score!  

[https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem](https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem) · Easy

Convert `arr` to a `set` first to strip out duplicate max scores, then sort and grab `[-2]`.
`Time: O(n log n), Space: O(n)` due to deduplicating into a set and sorting.
A single-pass `O(n)` / `O(1)` scan tracking the top two values is faster, but this one-liner is cleaner for small `n`.
Gotcha: `[-2]` assumes at least 2 distinct scores exist (otherwise `IndexError`), and `arr` is a single-use `map` iterator.
