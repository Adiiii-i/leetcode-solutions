# Longest Arithmetic Sequence After Changing At Most One Element

[https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/) · Medium

Precompute `left[i]` (longest arithmetic subarray ending at `i`) and `right[i]` (starting at `i`). Changing an endpoint just gives `left[i] + 1` or `right[i] + 1`. To bridge across `i` by changing `nums[i]`, `nums[i + 1] - nums[i - 1]` has to be even so the new step `d` is an integer, and I can only stitch `left[i - 1]` or `right[i + 1]` onto `1` if their existing step matches `d`.

Gotcha: easy to forget the `diff % 2 == 0` check or blindly add `left[i - 1] + right[i + 1]` without verifying both sides actually share the same difference `d`.

Time: O(n), Space: O(n)
