"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
Pattern: Binary Search on Answer (Greedy Feasibility Check)
Time: O(n log(sum(weights))), Space: O(1)
"""

from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # Capacity must carry the heaviest package; sum(weights) ships everything in one day
        lo, hi = max(weights), sum(weights)

        while lo < hi:
            mid = (lo + hi) // 2
            # Greedy: fill each day until the next package would overflow
            need, cur = 1, 0
            for w in weights:
                if cur + w > mid:
                    need += 1
                    cur = 0
                cur += w
            if need <= days:
                hi = mid  # feasible -> try smaller capacity
            else:
                lo = mid + 1  # infeasible -> need more capacity

        return lo
