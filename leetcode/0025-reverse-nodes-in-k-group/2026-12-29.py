"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/reverse-nodes-in-k-group/
Pattern: Linked List (Dummy Head + In-place Group Reversal)
Time: O(n), Space: O(1)
"""
from typing import Optional


# Definition for singly-linked list (provided by LeetCode).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)  # dummy head so the first group needs no special case
        group_prev = dummy

        while True:
            # Find the k-th node of the current group; stop if fewer than k remain
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if kth is None:
                    return dummy.next
            group_next = kth.next

            # Reverse the group in place; the first node ends up pointing to group_next
            prev, curr = group_next, group_prev.next
            while curr is not group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # Reconnect: kth is the new group head, old first node is the new tail
            first = group_prev.next
            group_prev.next = kth
            group_prev = first
