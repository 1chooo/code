"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/merge-k-sorted-lists/
Pattern: Linked List + Heap (Min-Heap)
Time: O(N log k), Space: O(k)
"""

import heapq
from typing import List, Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Store (node.val, list_idx, node) so Python never compares ListNode
        # objects directly when two nodes share the same value.
        min_heap: list[tuple[int, int, ListNode]] = []
        for idx, head in enumerate(lists):
            if head is not None:
                heapq.heappush(min_heap, (head.val, idx, head))

        dummy = ListNode(0)
        tail = dummy

        while min_heap:
            _, idx, node = heapq.heappop(min_heap)
            tail.next = node
            tail = tail.next
            if node.next is not None:
                heapq.heappush(min_heap, (node.next.val, idx, node.next))

        return dummy.next
