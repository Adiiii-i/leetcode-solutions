# Replace Elements in an Array

[https://leetcode.com/problems/replace-elements-in-an-array/](https://leetcode.com/problems/replace-elements-in-an-array/) · Medium

Keep a `value -> index` map (`pos`) so each replacement is O(1) instead of scanning `nums` every time. For each `[old, new]`, pop `old` to get its index, update `nums[idx]` in place, and map `pos[new] = idx`.

Gotcha: this works because all elements stay distinct after every op (problem guarantees `old` is in `nums` and `new` isn't). Popping `old` rather than leaving stale keys keeps the map bounded to `n`.

Time: O(n + m), Space: O(n) where `n = len(nums)` and `m = len(operations)`.
