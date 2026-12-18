"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/kth-largest-element-in-an-array/
Pattern: Heap (Min-Heap of Size k)
Time: O(n log k), Space: O(k)
"""

import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Maintain a min-heap of the k largest elements seen so far.
        min_heap = nums[:k]
        heapq.heapify(min_heap)

        for num in nums[k:]:
            # Replace the smallest of the top-k whenever a larger number appears.
            if num > min_heap[0]:
                heapq.heapreplace(min_heap, num)

        # The root of the min-heap is the k-th largest element.
        return min_heap[0]
