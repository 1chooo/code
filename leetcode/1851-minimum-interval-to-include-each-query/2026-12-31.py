"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/minimum-interval-to-include-each-query/
Pattern: Intervals + Heap (Sort Queries Offline + Min-Heap by Size)
Time: O(n log n + q log q), Space: O(n + q)
"""
import heapq
from typing import List


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()  # by left endpoint
        ans = [-1] * len(queries)
        heap: List[tuple[int, int]] = []  # (size, right)
        i = 0

        # Process queries in increasing order, remembering original indices.
        for q, idx in sorted((q, idx) for idx, q in enumerate(queries)):
            # Add every interval that starts at or before q.
            while i < len(intervals) and intervals[i][0] <= q:
                left, right = intervals[i]
                heapq.heappush(heap, (right - left + 1, right))
                i += 1

            # Lazily drop intervals that end before q (they can't cover
            # q or any later query either).
            while heap and heap[0][1] < q:
                heapq.heappop(heap)

            if heap:
                ans[idx] = heap[0][0]

        return ans
