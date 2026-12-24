"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Pattern: Linked List / Two Pointers
Time: O(L), Space: O(1)
"""

from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(
        self, head: Optional[ListNode], n: int
    ) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        fast: Optional[ListNode] = dummy
        slow: Optional[ListNode] = dummy

        # Advance fast by n + 1 steps so slow lands right before the target node
        for _ in range(n + 1):
            assert fast is not None
            fast = fast.next

        # Move both pointers together until fast reaches the end
        while fast is not None:
            fast = fast.next
            assert slow is not None
            slow = slow.next

        # Remove the nth node from the end
        assert slow is not None and slow.next is not None
        slow.next = slow.next.next
        return dummy.next
