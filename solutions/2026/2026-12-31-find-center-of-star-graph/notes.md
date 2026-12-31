# Find Center of Star Graph

[https://leetcode.com/problems/find-center-of-star-graph/](https://leetcode.com/problems/find-center-of-star-graph/) · Easy

The center node connects to everything else, so it has to appear in every edge. That means it's guaranteed to be in both `edges[0]` and `edges[1]`—no need to build a degree map or scan the whole list.

Just grab the two nodes from the first edge and return whichever one shows up in the second. `Time: O(1), Space: O(1)`.

Only works because the problem guarantees a valid star graph (`n >= 3`, no duplicate edges); otherwise you'd actually have to count degrees.
