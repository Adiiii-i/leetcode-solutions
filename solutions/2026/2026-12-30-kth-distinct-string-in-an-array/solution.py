# Kth Distinct String in an Array (https://leetcode.com/problems/kth-distinct-string-in-an-array/)

from collections import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""
