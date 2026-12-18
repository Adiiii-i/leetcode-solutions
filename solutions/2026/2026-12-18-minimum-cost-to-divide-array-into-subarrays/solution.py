# Minimum Cost to Divide Array Into Subarrays (https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/)

from collections import deque


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        total_cost = sum(cost)
        dq = deque([(0, 0)])
        pref_num = 0
        pref_cost = 0

        for num, c in zip(nums, cost):
            pref_num += num
            pref_cost += c

            while (
                len(dq) >= 2
                and dq[0][0] * pref_num + dq[0][1] >= dq[1][0] * pref_num + dq[1][1]
            ):
                dq.popleft()

            m0, b0 = dq[0]
            dp = pref_num * pref_cost + k * total_cost + m0 * pref_num + b0

            m3 = -pref_cost
            b3 = dp - k * pref_cost
            while len(dq) >= 2:
                m1, b1 = dq[-2]
                m2, b2 = dq[-1]
                if (b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2):
                    dq.pop()
                else:
                    break
            dq.append((m3, b3))

        return dp
