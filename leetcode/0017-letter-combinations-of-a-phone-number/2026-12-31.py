"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/letter-combinations-of-a-phone-number/
Pattern: Backtracking
Time: O(4^n * n), Space: O(n) recursion (excluding output)
"""
from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Edge case: empty input yields no combinations (not [""])
        if not digits:
            return []

        phone = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        result: List[str] = []
        path: List[str] = []

        def backtrack(i: int) -> None:
            # One letter chosen for every digit -> record a full combination
            if i == len(digits):
                result.append("".join(path))
                return
            for ch in phone[digits[i]]:
                path.append(ch)      # choose
                backtrack(i + 1)     # explore next digit
                path.pop()           # un-choose

        backtrack(0)
        return result
