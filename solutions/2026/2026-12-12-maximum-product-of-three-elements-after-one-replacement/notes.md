# Maximum Product of Three Elements After One Replacement

[https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/) · Medium

Since the one replacement can be anywhere in `[-10^5, 10^5]`, I can always pick `+10^5` or `-10^5` to flip a negative product positive. That reduces the whole thing to tracking the two largest absolute values and multiplying them by `10**5`.

One small gotcha: use `>=` on the `first` check so duplicate maxes push the old `first` down into `second` instead of getting ignored.

`Time: O(n), Space: O(1)`
