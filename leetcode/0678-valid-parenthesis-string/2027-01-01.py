"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/valid-parenthesis-string/
Pattern: Greedy (Track Min/Max Open Count Range)
Time: O(n), Space: O(1)
"""


class Solution:
    def checkValidString(self, s: str) -> bool:
        # lo / hi = smallest / largest possible number of unmatched '('
        lo = hi = 0
        for ch in s:
            if ch == "(":
                lo += 1
                hi += 1
            elif ch == ")":
                lo -= 1
                hi -= 1
            else:  # '*' can be ')', '' or '('
                lo -= 1
                hi += 1

            # Even treating every '*' as '(' can't cover the ')' seen so far
            if hi < 0:
                return False
            # Open count can never be negative; clamp the lower bound
            lo = max(lo, 0)

        # Valid iff some choice leaves zero unmatched '('
        return lo == 0
