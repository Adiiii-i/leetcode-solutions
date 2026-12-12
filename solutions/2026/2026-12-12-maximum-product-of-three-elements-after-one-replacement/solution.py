# Maximum Product of Three Elements After One Replacement (https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/)

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0
        for x in nums:
            ax = abs(x)
            if ax >= first:
                first, second = ax, first
            elif ax > second:
                second = ax
        return first * second * 10**5
