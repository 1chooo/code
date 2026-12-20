"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/container-with-most-water/
Pattern: Two Pointers / Greedy
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_water = 0

        while left < right:
            # Area is bounded by the shorter vertical line
            width = right - left
            if height[left] < height[right]:
                max_water = max(max_water, height[left] * width)
                left += 1
            else:
                max_water = max(max_water, height[right] * width)
                right -= 1

        return max_water
