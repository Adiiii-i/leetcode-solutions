# Find All Groups of Farmland (https://leetcode.com/problems/find-all-groups-of-farmland/)

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        res = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 0:
                    continue
                if (r > 0 and land[r - 1][c] == 1) or (c > 0 and land[r][c - 1] == 1):
                    continue

                r2, c2 = r, c
                while r2 + 1 < rows and land[r2 + 1][c] == 1:
                    r2 += 1
                while c2 + 1 < cols and land[r][c2 + 1] == 1:
                    c2 += 1

                res.append([r, c, r2, c2])

        return res
