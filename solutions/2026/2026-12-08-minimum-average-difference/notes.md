# 2256. Minimum Average Difference

- **Difficulty:** Medium
- **Topics:** Array, Prefix Sum
- **Link:** https://leetcode.com/problems/minimum-average-difference/
- **Solved:** 2026-12-08

# LeetCode #2256: Minimum Average Difference (Medium)

## Approach
Compute `total_sum` up front, then make a single left-to-right pass while maintaining a running `prefix_sum`. At each index `i`, the left subarray's sum is `prefix_sum` (over `i + 1` elements) and the right subarray's sum is `total_sum - prefix_sum` (over `n - i - 1` elements), allowing both floor-divided averages and their absolute difference to be calculated in $O(1)$ time without building a prefix-sum array. Updating `best_idx` only on a strict improvement (`diff < min_diff`) naturally breaks ties in favor of the smallest index.

## Time Complexity
- **$O(n)$**: One pass for `sum(nums)` followed by a single $O(n)$ loop performing constant-time arithmetic per element.

## Space Complexity
- **$O(1)$**: Only scalar variables (`total_sum`, `prefix_sum`, `min_diff`, `best_idx`, and loop temporaries) are allocated beyond the input list.

## Edge Cases
- **Last index (`i == n - 1`)**: `right_count` is `0`, so `right_avg` is explicitly set to `0` to prevent `ZeroDivisionError` and match the problem definition for an empty right subarray.
- **Single-element array (`len(nums) == 1`)**: Immediately hits `right_count == 0` at `i = 0`, returning `0` with `abs(nums[0] - 0)`.
- **Duplicate minimum differences**: Using strict `<` (`diff < min_diff`) ensures the smallest index is preserved when multiple indices produce the same minimum difference.
