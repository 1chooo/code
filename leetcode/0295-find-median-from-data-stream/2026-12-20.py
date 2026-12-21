"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/find-median-from-data-stream/
Pattern: Heap / Design (Two Heaps)
Time: O(log n) addNum, O(1) findMedian; Space: O(n)
"""

import heapq


class MedianFinder:
    def __init__(self) -> None:
        # Max-heap (stored as negated values) for the smaller half
        self.small: list[int] = []
        # Min-heap for the larger half
        self.large: list[int] = []

    def addNum(self, num: int) -> None:
        # Push to small, then move its largest element to large to maintain ordering
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        # Keep len(small) == len(large) or len(small) == len(large) + 1
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0
