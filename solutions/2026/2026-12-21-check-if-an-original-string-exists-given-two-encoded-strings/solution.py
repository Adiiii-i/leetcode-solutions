# Check if an Original String Exists Given Two Encoded Strings (https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/)

from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_nums(s: str, start: int):
            num = 0
            for k in range(start, min(start + 3, len(s))):
                if not s[k].isdigit():
                    break
                num = num * 10 + int(s[k])
                yield k + 1, num

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit() and diff <= 0:
                return any(dfs(ni, j, diff + num) for ni, num in parse_nums(s1, i))

            if j < n2 and s2[j].isdigit() and diff >= 0:
                return any(dfs(i, nj, diff - num) for nj, num in parse_nums(s2, j))

            if diff < 0 and i < n1:
                return dfs(i + 1, j, diff + 1)

            if diff > 0 and j < n2:
                return dfs(i, j + 1, diff - 1)

            if diff == 0 and i < n1 and j < n2 and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
