# Bulb Switcher

[https://leetcode.com/problems/bulb-switcher/](https://leetcode.com/problems/bulb-switcher/) · Medium

Bulb `i` is toggled once per divisor. Since non-square numbers have divisors in pairs (even toggles -> off), only perfect squares end up on, so we just need the count of perfect squares `<= n`.

Use `math.isqrt(n)` instead of `int(math.sqrt(n))` to avoid float precision issues on huge `n`; `n = 0` also returns `0` cleanly.

`Time: O(1), Space: O(1)`
