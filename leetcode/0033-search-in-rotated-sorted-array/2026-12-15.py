"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/search-in-rotated-sorted-array/
Pattern: Binary Search
Time: O(log n), Space: O(1)
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            # At least one half [lo, mid] or [mid, hi] is always sorted.
            if nums[lo] <= nums[mid]:
                # Left half is sorted: is target inside it?
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                # Right half is sorted: is target inside it?
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1
