"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/minimum-size-subarray-sum/
Pattern: Sliding Window (Variable Size, Shrink While Valid)
Time: O(n), Space: O(1)
"""
from typing import List


class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        window_sum = 0
        best = float("inf")

        for right, x in enumerate(nums):
            window_sum += x  # expand window to include nums[right]
            # All numbers are positive, so shrinking only lowers the sum:
            # shrink as long as the window is still valid
            while window_sum >= target:
                best = min(best, right - left + 1)
                window_sum -= nums[left]
                left += 1

        return 0 if best == float("inf") else int(best)
