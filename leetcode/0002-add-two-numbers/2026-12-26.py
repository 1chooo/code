"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/add-two-numbers/
Pattern: Linked List (Dummy Head + Carry)
Time: O(max(m, n)), Space: O(1) extra (output list not counted)
"""
from typing import Optional


# Definition for singly-linked list (provided by LeetCode).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()  # dummy head avoids special-casing the first node
        tail = dummy
        carry = 0

        # Keep going while either list has digits or a carry remains
        while l1 or l2 or carry:
            total = carry
            if l1:
                total += l1.val
                l1 = l1.next
            if l2:
                total += l2.val
                l2 = l2.next

            # Split into the new carry and the digit for this position
            carry, digit = divmod(total, 10)
            tail.next = ListNode(digit)
            tail = tail.next

        return dummy.next
