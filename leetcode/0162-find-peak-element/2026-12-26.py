"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/find-peak-element/
Pattern: Binary Search
Time: O(log n), Space: O(1)
"""

from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        # Invariant: a peak is guaranteed to exist within [left, right]
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] < nums[mid + 1]:
                # Ascending slope: a peak must lie strictly to the right
                left = mid + 1
            else:
                # Descending slope: mid itself or an element to its left is a peak
                right = mid

        return left
