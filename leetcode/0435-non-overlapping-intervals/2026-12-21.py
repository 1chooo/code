"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/non-overlapping-intervals/
Pattern: Intervals / Greedy
Time: O(n log n), Space: O(1)
"""

from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0

        # Sort by end time so we always greedily keep the interval that finishes earliest
        intervals.sort(key=lambda x: x[1])

        removals = 0
        prev_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start < prev_end:
                # Overlap detected: drop the current interval (its end >= prev_end)
                removals += 1
            else:
                # No overlap (touching endpoints like [1, 2] and [2, 3] are valid)
                prev_end = end

        return removals
