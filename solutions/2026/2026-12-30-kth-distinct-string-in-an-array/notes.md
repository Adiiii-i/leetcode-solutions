# Kth Distinct String in an Array

[https://leetcode.com/problems/kth-distinct-string-in-an-array/](https://leetcode.com/problems/kth-distinct-string-in-an-array/) · Easy

Two-pass frequency count with `Counter(arr)`, then walk `arr` in order and decrement `k` whenever `counts[s] == 1` until `k == 0` (returning `""` if we run out).
You could iterate `counts` directly in Python 3.7+ since `Counter` preserves insertion order, though walking `arr` is just as simple and doesn't rely on dict ordering.
Gotcha: don't try to track distinct strings with a single `set` by toggling membership—a string appearing 3 times would get added back on the third hit.
`Time: O(n), Space: O(n)` (treating string hashing/comparison as `O(1)`, otherwise scaled by string length).
