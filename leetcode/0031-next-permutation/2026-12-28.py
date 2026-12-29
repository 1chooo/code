"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/next-permutation/
Pattern: Two Pointers (Find Pivot + Swap + Reverse Suffix)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)

        # 1. From the right, find the first pivot i with nums[i] < nums[i + 1].
        #    Everything to the right of i is non-increasing (the "max" suffix).
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            # 2. From the right, find the smallest element in the suffix
            #    that is still larger than nums[i], then swap them.
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]

        # 3. Reverse the suffix so it becomes the smallest (ascending) order.
        #    If no pivot (i == -1), this reverses the whole array -> lowest permutation.
        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
