"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/house-robber-ii/
Pattern: Dynamic Programming (1D DP / Circular -> Two Linear Cases)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        def rob_range(lo: int, hi: int) -> int:
            # Classic House Robber on nums[lo:hi] with rolling variables
            prev2 = prev1 = 0
            for k in range(lo, hi):
                prev2, prev1 = prev1, max(prev1, prev2 + nums[k])
            return prev1

        # First and last houses are adjacent: exclude one of them
        return max(rob_range(0, n - 1), rob_range(1, n))
