"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/house-robber/
Pattern: Dynamic Programming (1D DP / Space-Optimized)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        # prev2 = best up to i - 2, prev1 = best up to i - 1
        prev2 = 0
        prev1 = 0

        for num in nums:
            # Either skip current house (prev1) or rob it (prev2 + num)
            curr = max(prev1, prev2 + num)
            prev2 = prev1
            prev1 = curr

        return prev1
