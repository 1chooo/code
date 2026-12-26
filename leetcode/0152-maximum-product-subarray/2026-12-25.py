"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/maximum-product-subarray/
Pattern: Dynamic Programming (1D DP / Running Max & Min)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Track both max and min product ending at the current index,
        # because multiplying a negative number flips max and min.
        cur_max = nums[0]
        cur_min = nums[0]
        ans = nums[0]

        for num in nums[1:]:
            if num < 0:
                cur_max, cur_min = cur_min, cur_max

            # Either extend the previous subarray or start fresh at num
            cur_max = max(num, cur_max * num)
            cur_min = min(num, cur_min * num)
            ans = max(ans, cur_max)

        return ans
