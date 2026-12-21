# Check if an Original String Exists Given Two Encoded Strings

[https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/) · Hard

Track `(i, j, diff)` with memoized DFS, where `diff` is how many wildcard characters `s1` is currently ahead of `s2` (negative if `s2` leads). Whenever a side isn't ahead and sits on a digit, branch over 1–3 digit lengths to add/subtract from `diff`; otherwise consume a literal from the lagging side to bring `diff` toward 0, or match `s1[i] == s2[j]` when `diff == 0`.

Gotcha: only expand digits on `s1` when `diff <= 0` (and `s2` when `diff >= 0`) so `diff` stays bounded in `[-999, 999]` instead of growing unboundedly.

`Time: O(n1 * n2 * M), Space: O(n1 * n2 * M)` where `M ≈ 2000` is the bounded `diff` range (3-digit max).
