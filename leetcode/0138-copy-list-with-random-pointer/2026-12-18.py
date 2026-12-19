"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/copy-list-with-random-pointer/
Pattern: Linked List / Interleaving Nodes (O(1) Extra Space)
Time: O(n), Space: O(1)
"""

from typing import Optional


class Node:
    def __init__(
        self,
        x: int,
        next: Optional["Node"] = None,
        random: Optional["Node"] = None,
    ):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if not head:
            return None

        # Pass 1: Interleave each cloned node right after its original node
        curr = head
        while curr:
            copy = Node(curr.val, curr.next)
            curr.next = copy
            curr = copy.next

        # Pass 2: Assign random pointers for cloned nodes via original.random.next
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next

        # Pass 3: Separate the interleaved list into original and cloned lists
        dummy = Node(0)
        copy_tail = dummy
        curr = head
        while curr:
            copy = curr.next
            curr.next = copy.next
            copy_tail.next = copy
            copy_tail = copy
            curr = curr.next

        return dummy.next
