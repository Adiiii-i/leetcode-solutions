# 2256. Minimum Average Difference

- **Difficulty:** Medium
- **Topics:** Array, Prefix Sum
- **Link:** https://leetcode.com/problems/minimum-average-difference/
- **Solved:** 2026-12-09

# LeetCode #2256: Minimum Average Difference (Medium)

### Approach
Precompute `total_sum` of the array so that at each split index `i`, both partition sums can be obtained in $O(1)$ time using a running `prefix_sum` (with the right sum equal to `total_sum - prefix_sum`). For each index, compute the floored integer averages for the left (`i + 1` elements) and right (`n - i - 1` elements, defaulting to `0` when empty) partitions and track the minimum absolute difference. Using strict inequality (`diff < min_diff`) ensures that ties automatically preserve the smallest index.

### Time Complexity
- **$O(n)$**: One linear pass to compute `total_sum` followed by a single pass through `nums`, performing constant-time arithmetic per element.

### Space Complexity
- **$O(1)$**: Only a fixed number of scalar variables (`total_sum`, `prefix_sum`, `min_diff`, `best_index`) are maintained beyond the input list.

### Edge Cases
- **Single-element array (`n = 1`)**: At `i = 0`, `right_count` is `0`; the `right_count > 0` guard prevents division by zero, sets `right_avg = 0`, and returns `0`.
- **Final index (`i = n - 1`)**: The right subarray is empty at the last index for any input length, which is handled uniformly by defaulting `right_avg` to `0`.
- **Tied minimum differences (e.g., all zeros)**: Updating `best_index` only when `diff < min_diff` guarantees the smallest index is returned on ties.
