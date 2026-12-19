"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/insert-interval/
Pattern: Intervals
Time: O(N), Space: O(N)
"""

from typing import List


class Solution:
    def insert(
        self, intervals: List[List[int]], newInterval: List[int]
    ) -> List[List[int]]:
        result: List[List[int]] = []
        i = 0
        n = len(intervals)
        new_start, new_end = newInterval

        # 1. Add all intervals that end strictly before newInterval starts
        while i < n and intervals[i][1] < new_start:
            result.append(intervals[i])
            i += 1

        # 2. Merge all intervals that overlap with newInterval
        while i < n and intervals[i][0] <= new_end:
            new_start = min(new_start, intervals[i][0])
            new_end = max(new_end, intervals[i][1])
            i += 1
        result.append([new_start, new_end])

        # 3. Add all remaining intervals that start after newInterval ends
        while i < n:
            result.append(intervals[i])
            i += 1

        return result
