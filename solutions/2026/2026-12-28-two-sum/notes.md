# Two Sum

[https://leetcode.com/problems/two-sum/](https://leetcode.com/problems/two-sum/) · Easy

Single-pass hash map storing `num -> index` as I go. For each number, check if `target - num` is already in `seen` and return both indices right away.

Just make sure to do the lookup before inserting `seen[num] = i`, otherwise an element can accidentally pair with itself (e.g. `3` when `target = 6`).

Time: O(n), Space: O(n)
