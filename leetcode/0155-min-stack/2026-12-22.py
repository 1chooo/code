"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/min-stack/
Pattern: Stack / Design
Time: O(1) per operation, Space: O(n)
"""


class MinStack:
    def __init__(self) -> None:
        self._stack: list[int] = []
        # Stores the running minimum; duplicates are pushed to stay in sync on pop.
        self._min_stack: list[int] = []

    def push(self, val: int) -> None:
        self._stack.append(val)
        if not self._min_stack or val <= self._min_stack[-1]:
            self._min_stack.append(val)

    def pop(self) -> None:
        val = self._stack.pop()
        if val == self._min_stack[-1]:
            self._min_stack.pop()

    def top(self) -> int:
        return self._stack[-1]

    def getMin(self) -> int:
        return self._min_stack[-1]
