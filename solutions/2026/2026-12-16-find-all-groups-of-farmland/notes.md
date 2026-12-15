# Find All Groups of Farmland

[https://leetcode.com/problems/find-all-groups-of-farmland/](https://leetcode.com/problems/find-all-groups-of-farmland/) · Medium

Since every farmland group is a rectangle and no two groups touch, I only need to trigger on the top-left corner of each group—any `1` with a `1` above it or to its left gets skipped. From a top-left `(r, c)`, walk straight down column `c` to find `r2` and straight right along row `r` to find `c2`.

Gotcha: this skips mutating `land` (unlike DFS/BFS marking), but it relies completely on the guarantee that groups are isolated rectangles.

Time: `O(m * n)` — each cell is hit once in the outer loop, and the `while` loops only walk the top and left borders of disjoint rectangles.
Space: `O(1)` extra (excluding the output list).
