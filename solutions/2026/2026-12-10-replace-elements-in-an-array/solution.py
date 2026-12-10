# Replace Elements in an Array (https://leetcode.com/problems/replace-elements-in-an-array/)

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num: i for i, num in enumerate(nums)}
        for old, new in operations:
            idx = pos.pop(old)
            nums[idx] = new
            pos[new] = idx
        return nums
