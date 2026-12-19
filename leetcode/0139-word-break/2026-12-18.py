"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/word-break/
Pattern: Dynamic Programming (1D DP + Hash Set)
Time: O(n * L^2), Space: O(n + M)
"""

from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        if not word_set:
            return False

        n = len(s)
        max_len = max(len(w) for w in word_set)

        # dp[i] is True if prefix s[:i] can be segmented into dictionary words
        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(1, n + 1):
            # Only check substrings up to max_len characters ending at i
            start = max(0, i - max_len)
            for j in range(start, i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break

        return dp[n]
