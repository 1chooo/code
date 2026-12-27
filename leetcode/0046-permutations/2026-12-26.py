"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/permutations/
Pattern: Backtracking
Time: O(n * n!), Space: O(n) (excluding output)
"""

from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res: List[List[int]] = []
        path: List[int] = []
        used = [False] * len(nums)

        def backtrack() -> None:
            # A full-length path is one complete permutation
            if len(path) == len(nums):
                res.append(path[:])  # copy, since path keeps mutating
                return
            for i, num in enumerate(nums):
                if used[i]:
                    continue
                # Choose
                used[i] = True
                path.append(num)
                # Explore
                backtrack()
                # Un-choose (restore state for the next branch)
                path.pop()
                used[i] = False

        backtrack()
        return res
