"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-common-subsequence/
Pattern: Dynamic Programming (2D DP, Space-Optimized)
Time: O(m * n), Space: O(min(m, n))
"""


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Keep text2 as the shorter string to minimize auxiliary space.
        if len(text1) < len(text2):
            text1, text2 = text2, text1

        n = len(text2)
        prev = [0] * (n + 1)

        # prev[j] holds the LCS length for the previous prefix of text1 and text2[:j].
        for c1 in text1:
            curr = [0] * (n + 1)
            for j, c2 in enumerate(text2, start=1):
                if c1 == c2:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = prev[j] if prev[j] >= curr[j - 1] else curr[j - 1]
            prev = curr

        return prev[n]
