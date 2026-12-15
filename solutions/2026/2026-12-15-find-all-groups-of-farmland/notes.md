# Find All Groups of Farmland

[https://leetcode.com/problems/find-all-groups-of-farmland/](https://leetcode.com/problems/find-all-groups-of-farmland/) · Medium

Since every farmland group is a solid, isolated rectangle, I only need to detect each rectangle's top-left corner—a `1` with no `1` directly above or to its left. From there, I just walk down along the first column and right along the first row to find `r2` and `c2`.

No need for DFS/BFS or mutating the grid in place. The catch is that this relies on the problem's guarantee that groups are non-adjacent rectangles; it'd break if shapes could touch or be irregular.

Time: `O(m * n)` (each cell is only walked over a constant number of times), Space: `O(1)` excluding the output.
