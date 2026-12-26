# Toggle Light Bulbs

[https://leetcode.com/problems/toggle-light-bulbs/](https://leetcode.com/problems/toggle-light-bulbs/) · Easy

Just track the currently-on bulbs in a `set`—add if it's not there, remove if it is—and sort what's left at the end.
`set` ops are O(1) average, so the pass is linear and the final sort dominates when most bulbs stay on.
Gotcha: don't return `list(on)` directly since set iteration order is arbitrary; if bulb IDs are small/bounded you could use a boolean array instead to skip sorting.
`Time: O(n log n), Space: O(n)`
