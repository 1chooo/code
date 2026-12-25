"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/partition-equal-subset-sum/
Pattern: Dynamic Programming (0/1 Knapsack)
Time: O(n * target), Space: O(target) where target = sum(nums) // 2
"""

from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        # An odd total sum can never be split into two equal integer subsets.
        if total % 2 != 0:
            return False

        target = total // 2
        # dp[s] is True iff some subset of processed elements sums to s.
        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            # Any single element larger than target makes an equal split impossible.
            if num > target:
                return False
            # Iterate backwards so each element is used at most once (0/1 knapsack).
            for s in range(target, num - 1, -1):
                if dp[s - num]:
                    dp[s] = True
            if dp[target]:
                return True

        return dp[target]
