"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/product-of-array-except-self/
Pattern: Prefix / Suffix Products
Time: O(n), Space: O(1) extra (output array excluded)
"""
from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n

        # Pass 1: answer[i] = product of everything to the LEFT of i
        prefix = 1
        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]

        # Pass 2: multiply in the product of everything to the RIGHT of i
        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]

        return answer
