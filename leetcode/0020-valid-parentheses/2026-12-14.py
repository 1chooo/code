"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/valid-parentheses/
Pattern: Stack
Time: O(n), Space: O(n)
"""


class Solution:
    def isValid(self, s: str) -> bool:
        # map each closing bracket to its matching opening bracket
        pairs = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []
        for ch in s:
            if ch in pairs:
                # closing bracket must match the most recent unmatched opener
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        # every opener must have been closed
        return not stack
