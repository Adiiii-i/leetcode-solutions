# Remove Duplicates from Sorted Array

[https://leetcode.com/problems/remove-duplicates-from-sorted-array/](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) · Easy

Since `nums` is sorted, duplicates sit next to each other. I keep a `write` pointer at `1` and scan with `read` from `1` onward—whenever `nums[read] != nums[read - 1]`, I copy it to `nums[write]` and bump `write`.

Gotcha: return `write` directly (not `write + 1`), and leave whatever's past index `write` alone since only the first `k` elements are checked. Starting at `1` assumes `nums` isn't empty.

`Time: O(n), Space: O(1)`
