"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/decode-ways/
Pattern: Dynamic Programming (1D DP / Rolling Variables)
Time: O(n), Space: O(1)
"""


class Solution:
    def numDecodings(self, s: str) -> int:
        # dp[i] = number of ways to decode s[:i]
        # prev2 = dp[i - 2], prev1 = dp[i - 1]
        prev2, prev1 = 1, 0 if s[0] == "0" else 1

        for i in range(1, len(s)):
            cur = 0
            # Single digit: s[i] alone is valid only if it is not '0'
            if s[i] != "0":
                cur += prev1
            # Two digits: s[i-1:i+1] must be in "10".."26" (no leading zero)
            if 10 <= int(s[i - 1 : i + 1]) <= 26:
                cur += prev2
            prev2, prev1 = prev1, cur

        return prev1
