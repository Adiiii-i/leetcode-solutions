# 2256. Minimum Average Difference

- **Difficulty:** Medium
- **Topics:** Array, Prefix Sum
- **Link:** https://leetcode.com/problems/minimum-average-difference/
- **Solved:** 2026-12-08

## LeetCode #2256: Minimum Average Difference (Medium)

### Approach
Precompute `total_sum` once, then scan `nums` left-to-right while maintaining a running `prefix_sum` for `nums[0..i]`. At each index `i`, the left sum is `prefix_sum` (over `i + 1` elements) and the right sum is `total_sum - prefix_sum` (over `n - i - 1` elements), allowing both integer-floored averages and their absolute difference to be computed in $O(1)$ time without building a prefix-sum array. Using a strict `<` check (`diff < min_diff`) ensures that ties automatically preserve the smallest index.

### Time Complexity
- **$O(n)$**: Computing `sum(nums)` takes $O(n)$, followed by a single $O(n)$ pass doing $O(1)$ arithmetic per element.

### Space Complexity
- **$O(1)$**: Only scalar accumulators and tracking variables (`n`, `total_sum`, `prefix_sum`, `min_diff`, `best_index`, etc.) are stored.

### Edge Cases
- **Last index (`i = n - 1`)**: The right subarray is empty (`right_count == 0`), so `right_avg` must default to `0` to avoid division by zero.
- **Single-element array (`n = 1`)**: Only `i = 0` is evaluated with `right_count = 0`, returning `0` cleanly.
- **Tie-breaking**: Multiple indices can yield the same minimum average difference; updating `best_index` only when `diff < min_diff` guarantees the smallest index is returned.
