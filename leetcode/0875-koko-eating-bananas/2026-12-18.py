"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/koko-eating-bananas/
Pattern: Binary Search (Search on Answer Space)
Time: O(n log m), Space: O(1)
"""

from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Search space for eating speed k is [1, max(piles)]
        left, right = 1, max(piles)

        while left < right:
            mid = left + (right - left) // 2
            # Ceiling division: hours needed at speed mid
            hours = sum((pile + mid - 1) // mid for pile in piles)

            if hours <= h:
                # mid is feasible; try to find a smaller valid speed
                right = mid
            else:
                # mid is too slow; must eat faster
                left = mid + 1

        return left
