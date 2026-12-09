# Sparse Arrays

[https://www.hackerrank.com/challenges/sparse-arrays/problem](https://www.hackerrank.com/challenges/sparse-arrays/problem) · Medium

Instead of scanning `stringList` for every query (`O(n * q)`), I just build a frequency map upfront with `Counter(stringList)` and look up each query in `O(1)` average time.

`Time: O(n + q), Space: O(n)` (or `O((n + q) * k)` if you factor in max string length `k` for hashing).

Nice thing about `Counter` here is missing keys return `0` without raising `KeyError` or mutating the map on lookup like `defaultdict(int)` would.
