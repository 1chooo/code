"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/trapping-rain-water/
Pattern: Two Pointers
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        left, right = 0, len(height) - 1
        left_max, right_max = height[left], height[right]
        water = 0

        # Always advance the side with the smaller max boundary,
        # since that side's max alone bottlenecks the trapped water.
        while left < right:
            if left_max <= right_max:
                left += 1
                left_max = max(left_max, height[left])
                water += left_max - height[left]
            else:
                right -= 1
                right_max = max(right_max, height[right])
                water += right_max - height[right]

        return water
