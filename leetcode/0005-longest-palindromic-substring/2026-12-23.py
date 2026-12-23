"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-palindromic-substring/
Pattern: Two Pointers (Expand Around Center)
Time: O(n^2), Space: O(1)
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return s

        best_start = 0
        best_len = 1

        def expand(left: int, right: int) -> None:
            nonlocal best_start, best_len
            # Expand outward while characters at both ends match
            while left >= 0 and right < n and s[left] == s[right]:
                curr_len = right - left + 1
                if curr_len > best_len:
                    best_start = left
                    best_len = curr_len
                left -= 1
                right += 1

        for i in range(n):
            expand(i, i)      # Odd-length palindromes centered at i
            expand(i, i + 1)  # Even-length palindromes centered between i and i + 1

        return s[best_start : best_start + best_len]
