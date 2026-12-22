"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/jump-game/
Pattern: Greedy
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Track the farthest index reachable as we scan left to right.
        farthest = 0
        last_index = len(nums) - 1

        for i, max_step in enumerate(nums):
            # If the current index is beyond our reach, we cannot proceed.
            if i > farthest:
                return False

            farthest = max(farthest, i + max_step)
            if farthest >= last_index:
                return True

        return True
