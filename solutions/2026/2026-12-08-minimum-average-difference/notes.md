# 2256. Minimum Average Difference

- **Difficulty:** Medium
- **Topics:** Array, Prefix Sum
- **Link:** https://leetcode.com/problems/minimum-average-difference/
- **Solved:** 2026-12-08

## LeetCode #2256 — Minimum Average Difference (Medium)

### Approach
Precompute `total_sum` so that at each index `i`, the left subarray sum (`prefix_sum`) and right subarray sum (`total_sum - prefix_sum`) are both known in $O(1)$ time without building a prefix-sum array. Integer floor division (`//`) gives both partition averages, with `right_avg` defaulting to `0` when the right partition is empty (`i == n - 1`). Tracking `min_diff` with a strict `<` check guarantees the smallest index is kept when multiple indices yield the same minimum difference.

### Time Complexity
$O(n)$, where $n = \text{len}(\text{nums})$ — `sum(nums)` and the single `for` loop each make one linear pass with $O(1)$ work per element.

### Space Complexity
$O(1)$ auxiliary space — only scalar variables (`total_sum`, `prefix_sum`, `min_diff`, `best_index`, and loop counters) are stored.

### Edge Cases
- **Empty right partition (`i == n - 1`, including `n == 1`)**: `right_count` is `0`, so the `if right_count > 0 else 0` guard prevents `ZeroDivisionError` and treats the right average as `0`.
- **Tied minimum differences**: Using strict `diff < min_diff` preserves the earliest index (`best_index`) rather than overwriting on equality.
- **All-zero or uniform arrays**: `diff` is `0` at `i = 0`, and strict `<` immediately locks in `best_index = 0` without unnecessary updates.
