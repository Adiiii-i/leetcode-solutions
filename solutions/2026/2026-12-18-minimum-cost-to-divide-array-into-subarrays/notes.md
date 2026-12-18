# Minimum Cost to Divide Array Into Subarrays

[https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/](https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/) · Hard

Rewriting the `k * i` subarray penalty as adding `k * (total_cost - pref_cost[j])` at each split eliminates the subarray-count dimension, leaving `dp[i] = pref_num[i] * pref_cost[i] + k * total_cost + min_j(-pref_cost[j] * pref_num[i] + dp[j] - k * pref_cost[j])`.
Because `pref_num` is increasing and the line slopes `-pref_cost` are decreasing, a monotonic deque Convex Hull Trick handles queries and hull updates in amortized `O(1)` per element.
Gotcha: watch the cross-product direction `(b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2)` for decreasing slopes, and seed the deque with `(0, 0)`.

`Time: O(n), Space: O(n)`
