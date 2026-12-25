"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/jump-game-ii/
Pattern: Greedy (Implicit BFS)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        current_end = 0  # End of the range reachable with `jumps` jumps
        farthest = 0  # Farthest index reachable with `jumps + 1` jumps

        # Stop at len(nums) - 2 because once we reach the last index, no more jumps are needed
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == current_end:
                jumps += 1
                current_end = farthest
                if current_end >= len(nums) - 1:
                    break

        return jumps
