"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/find-the-duplicate-number/
Pattern: Linked List Cycle Detection (Floyd's Tortoise and Hare)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Treat index i -> nums[i] as a "next" pointer. Values are in [1, n],
        # so index 0 is never pointed to and the duplicate value is the
        # entrance of the cycle.
        slow = fast = nums[0]

        # Phase 1: find a meeting point inside the cycle.
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # Phase 2: restart one pointer; moving both one step at a time,
        # they meet at the cycle entrance (the duplicate).
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
