"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/subsets/
Pattern: Backtracking
Time: O(n * 2^n), Space: O(n) auxiliary (O(n * 2^n) output)
"""

from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result: List[List[int]] = []
        path: List[int] = []

        def backtrack(start: int) -> None:
            # Record a snapshot of the current subset at every recursion node.
            result.append(path.copy())

            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return result
