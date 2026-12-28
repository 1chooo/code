"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-palindromic-substring/
Pattern: Two Pointers (Expand Around Center)
Time: O(n^2), Space: O(1)
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        start, end = 0, 0  # inclusive bounds of best palindrome so far

        def expand(left: int, right: int) -> tuple[int, int]:
            # Grow outward while both ends match
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
            # Step back to the last valid (matching) bounds
            return left + 1, right - 1

        for i in range(n):
            # Odd-length center (i, i) and even-length center (i, i + 1)
            for left, right in (expand(i, i), expand(i, i + 1)):
                if right - left > end - start:
                    start, end = left, right

        return s[start : end + 1]
