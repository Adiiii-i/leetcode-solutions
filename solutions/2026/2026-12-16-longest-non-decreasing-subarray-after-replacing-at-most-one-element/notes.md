# Longest Non-Decreasing Subarray After Replacing at Most One Element

[https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/) · Medium

Precompute `left[i]` (longest non-decreasing run ending at `i`) and `right[i]` (starting at `i`). When replacing `nums[i]`, if `nums[i - 1] <= nums[i + 1]` we can bridge both sides (`left[i - 1] + 1 + right[i + 1]`), otherwise we just tack `1` onto whichever side is longer.

Gotcha: make sure to handle replacing the endpoints (`1 + right[1]` and `left[-2] + 1`) and the `n <= 2` base case separately so the main loop stays clean.

Time: `O(n)`, Space: `O(n)`.
