"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/3sum/
Pattern: Two Pointers (Sort + Fix One + Converge)
Time: O(n^2), Space: O(1) extra (excluding sort and output)
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res: List[List[int]] = []
        for i in range(n - 2):
            # Smallest value is positive -> no triplet can sum to 0
            if nums[i] > 0:
                break
            # Skip duplicate anchors
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            lo, hi = i + 1, n - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if total < 0:
                    lo += 1
                elif total > 0:
                    hi -= 1
                else:
                    res.append([nums[i], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    # Skip duplicate second values
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
        return res
