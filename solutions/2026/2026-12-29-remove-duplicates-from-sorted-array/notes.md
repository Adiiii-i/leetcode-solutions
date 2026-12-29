# Remove Duplicates from Sorted Array

[https://leetcode.com/problems/remove-duplicates-from-sorted-array/](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) · Easy

Since `nums` is already sorted, duplicates are grouped together, so a two-pointer in-place overwrite works cleanly.
Keep `k` as the write index for the next unique value (starting at `1`), and scan `i` forward from `1`, copying `nums[i]` whenever it differs from `nums[k - 1]`.
Watch out for the empty-list guard at the top—without it, starting `k = 1` would return `1` on `[]`, and `k` already equals the unique count at the end (no `+ 1` needed).
`Time: O(n), Space: O(1)`
