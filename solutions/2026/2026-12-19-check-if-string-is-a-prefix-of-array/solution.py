# Check If String Is a Prefix of Array (https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/)

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        for word in words:
            if not s.startswith(word, i):
                return False
            i += len(word)
            if i == len(s):
                return True
        return False
