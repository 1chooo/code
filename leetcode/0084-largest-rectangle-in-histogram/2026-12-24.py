"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/largest-rectangle-in-histogram/
Pattern: Stack (Monotonic Stack)
Time: O(n), Space: O(n)
"""

from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Monotonic increasing stack storing (start_index, height)
        stack: List[tuple[int, int]] = []
        max_area = 0

        for i, h in enumerate(heights):
            start = i
            # Pop taller bars whose right boundary ends at index i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                max_area = max(max_area, height * (i - idx))
                start = idx
            stack.append((start, h))

        # Flush remaining bars extending to the right end of the histogram
        n = len(heights)
        for idx, height in stack:
            max_area = max(max_area, height * (n - idx))

        return max_area
