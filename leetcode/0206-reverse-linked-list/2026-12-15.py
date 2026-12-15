"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/reverse-linked-list/
Pattern: Linked List (Iterative Pointer Reversal)
Time: O(n), Space: O(1)
"""

from typing import Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev: Optional[ListNode] = None
        curr = head
        while curr:
            # Save next before breaking the link
            nxt = curr.next
            # Reverse the pointer
            curr.next = prev
            # Advance both pointers
            prev, curr = curr, nxt
        # prev is the new head when curr runs off the end
        return prev
