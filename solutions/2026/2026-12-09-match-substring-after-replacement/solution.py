# LeetCode 2301. Match Substring After Replacement (Hard)
# URL: https://leetcode.com/problems/match-substring-after-replacement/
# Date: 2026-12-09

from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        pos_mask = defaultdict(int)
        for i, ch in enumerate(s):
            pos_mask[ch] |= 1 << i

        match_mask = pos_mask.copy()
        for old, new in mappings:
            match_mask[old] |= pos_mask[new]

        valid = (1 << (n - m + 1)) - 1
        for j, ch in enumerate(sub):
            valid &= match_mask[ch] >> j
            if not valid:
                return False
        return True
