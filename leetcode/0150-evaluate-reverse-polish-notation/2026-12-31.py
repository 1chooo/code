"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/evaluate-reverse-polish-notation/
Pattern: Stack
Time: O(n), Space: O(n)
"""
from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack: List[int] = []
        for token in tokens:
            if token in {"+", "-", "*", "/"}:
                # Pop order matters: the right operand is on top
                b = stack.pop()
                a = stack.pop()
                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    # Division truncates toward zero (Python's // floors, so avoid it)
                    stack.append(int(a / b))
            else:
                # Operand (may be negative, e.g. "-11")
                stack.append(int(token))
        return stack[0]
