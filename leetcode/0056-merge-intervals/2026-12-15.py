"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/merge-intervals/
Pattern: Intervals / Sorting
Time: O(n log n), Space: O(n)
"""

from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Sort by start so overlapping intervals become adjacent.
        intervals.sort(key=lambda x: x[0])
        merged: List[List[int]] = []
        for start, end in intervals:
            # Overlaps (or touches) the last merged interval: extend its end.
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged
