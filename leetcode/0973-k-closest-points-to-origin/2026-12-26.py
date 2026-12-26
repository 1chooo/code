"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/k-closest-points-to-origin/
Pattern: Heap (Max-Heap of size k)
Time: O(n log k), Space: O(k)
"""
import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Max-heap via negated distance: (-dist, x, y)
        heap: List[tuple[int, int, int]] = []

        for x, y in points:
            dist = x * x + y * y  # squared distance; sqrt is unnecessary for comparison
            if len(heap) < k:
                heapq.heappush(heap, (-dist, x, y))
            elif -heap[0][0] > dist:
                # Closer than the farthest point kept so far: swap it out
                heapq.heapreplace(heap, (-dist, x, y))

        return [[x, y] for _, x, y in heap]
