"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/two-sum/
Pattern: Arrays & Hashing (one-pass hash map)
Time: O(n), Space: O(n)
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # value -> index of numbers seen so far
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            complement = target - num
            # check BEFORE inserting so we never pair an element with itself
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []  # problem guarantees exactly one solution
