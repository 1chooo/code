"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/palindrome-partitioning/
Pattern: Backtracking + Palindrome DP Precompute
Time: O(n * 2^n), Space: O(n^2)
"""

from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)

        # is_pal[i][j] is True when s[i..j] is a palindrome (fill from the bottom up)
        is_pal = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i < 2 or is_pal[i + 1][j - 1]):
                    is_pal[i][j] = True

        res: List[List[str]] = []
        path: List[str] = []

        def backtrack(start: int) -> None:
            # Consumed the whole string: record a copy of the current partition
            if start == n:
                res.append(path[:])
                return
            # Try every palindromic prefix s[start..end], then recurse on the rest
            for end in range(start, n):
                if is_pal[start][end]:
                    path.append(s[start:end + 1])
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return res
