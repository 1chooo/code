"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/generate-parentheses/
Pattern: Backtracking
Time: O(4^n / sqrt(n)), Space: O(n)
"""

from typing import List


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res: List[str] = []
        path: List[str] = []

        def backtrack(open_count: int, close_count: int) -> None:
            if len(path) == 2 * n:
                res.append("".join(path))
                return

            # Add '(' whenever we still have unused opening parentheses
            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count)
                path.pop()

            # Add ')' only if it can match an existing unclosed '('
            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1)
                path.pop()

        backtrack(0, 0)
        return res
