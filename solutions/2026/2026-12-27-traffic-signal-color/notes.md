# Traffic Signal Color

[https://leetcode.com/problems/traffic-signal-color/](https://leetcode.com/problems/traffic-signal-color/) · Easy

Just a straightforward condition check: `0` maps to `"Green"`, `30` maps to `"Orange"`, `(30, 90]` maps to `"Red"`, and everything else falls through to `"Invalid"`.

Watch the boundaries—values in `1..29`, negative numbers, and anything `> 90` are all invalid, and `30` is strictly Orange while `90` is inclusive for Red.

`Time: O(1), Space: O(1)`
