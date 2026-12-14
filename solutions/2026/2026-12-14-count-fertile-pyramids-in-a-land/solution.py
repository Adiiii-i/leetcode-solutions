# Count Fertile Pyramids in a Land (https://leetcode.com/problems/count-fertile-pyramids-in-a-land/)

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            ans = 0
            prev = mat[-1][:]
            for r in range(m - 2, -1, -1):
                curr = mat[r][:]
                for c in range(1, n - 1):
                    if curr[c]:
                        val = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        curr[c] = val
                        ans += val - 1
                prev = curr
            return ans

        return count(grid) + count(grid[::-1])
