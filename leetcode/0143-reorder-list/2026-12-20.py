"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/reorder-list/
Pattern: Linked List (Fast & Slow Pointers + Reverse + Merge)
Time: O(n), Space: O(1)
"""

from typing import Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next:
            return

        # 1. Find the end of the first half using slow/fast pointers
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Split the list and reverse the second half in-place
        second = slow.next
        slow.next = None  # Break link to prevent a cycle
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt

        # 3. Interleave the first half and the reversed second half
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2
