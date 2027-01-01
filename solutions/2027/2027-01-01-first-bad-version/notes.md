# First Bad Version

[https://leetcode.com/problems/first-bad-version/](https://leetcode.com/problems/first-bad-version/) · Easy

Standard lower-bound binary search over `[1, n]` to find the first `True` in a monotonic `[False..., True...]` range.
When `isBadVersion(mid)` is true, `mid` might still be the answer, so keep it in bounds with `right = mid`; otherwise skip past it with `left = mid + 1`.
Using `left < right` exits cleanly with `left == right` pointing right at the first bad version.
Gotcha: don't do `right = mid - 1` (you can drop the answer) or `while left <= right` with `right = mid` (infinite loop when `left == right`).
Time: `O(log n)`, Space: `O(1)`.
