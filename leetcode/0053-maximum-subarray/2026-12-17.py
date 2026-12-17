"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/maximum-subarray/
Pattern: Greedy / Kadane's Algorithm (1D DP)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Initialize with the first element to handle all-negative arrays
        curr_sum = best_sum = nums[0]

        for x in nums[1:]:
            # Either extend the previous subarray or start fresh at x
            curr_sum = max(x, curr_sum + x)
            if curr_sum > best_sum:
                best_sum = curr_sum

        return best_sum
