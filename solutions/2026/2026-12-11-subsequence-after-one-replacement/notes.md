# Subsequence After One Replacement

[https://leetcode.com/problems/subsequence-after-one-replacement/](https://leetcode.com/problems/subsequence-after-one-replacement/) · Medium

Precompute `right[i]` as the rightmost start index in `t` where `s[i:]` can match as a subsequence, using `right[n] = m` as a sentinel.
Then scan `s` left-to-right tracking the next available index `j` after matching `s[:i]`: if `j < right[i + 1]`, there's at least one char left between the prefix and suffix in `t`, so replacing `s[i]` with `t[j]` works.
Gotcha: initialize `right` to `-1` so unmatchable suffixes naturally fail `j < right[i + 1]`, and check that condition before advancing `j` for `s[i]`.
Time: `O(n + m)`, Space: `O(n)`.
