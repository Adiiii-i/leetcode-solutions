# Subsequence After One Replacement (https://leetcode.com/problems/subsequence-after-one-replacement/)

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        right = [-1] * (n + 1)
        right[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1

        j = 0
        for i in range(n):
            if j < right[i + 1]:
                return True
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                return False
            j += 1

        return False
