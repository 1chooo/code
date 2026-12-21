"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
Pattern: Binary Search
Time: O(log n), Space: O(1)
"""

from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        # Narrow down until left == right, pointing at the minimum element
        while left < right:
            mid = left + (right - left) // 2

            # If mid is greater than right, the rotation pivot (minimum) is strictly to the right
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                # Otherwise, mid itself could be the minimum, so keep it in the search space
                right = mid

        return nums[left]
