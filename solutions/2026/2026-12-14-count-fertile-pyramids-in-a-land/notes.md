# Count Fertile Pyramids in a Land

[https://leetcode.com/problems/count-fertile-pyramids-in-a-land/](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/) · Hard

Bottom-up DP where `curr[c]` tracks the tallest upright pyramid with its apex at `(r, c)`: `1 + min(prev[c - 1], prev[c], prev[c + 1])`. A pyramid needs height >= 2, so each apex adds `val - 1` to the answer.

To handle inverse pyramids without duplicating the loop, just run the exact same pass on `grid[::-1]`.

Gotcha: skip columns `0` and `n - 1` since an apex on the edge has no room to expand, and slice-copy the rows (`[:]`) so `grid` isn't mutated before the flipped pass.

Time: `O(m * n)`, Space: `O(m + n)` (rolling 1D DP rows + shallow `grid[::-1]` copy).
