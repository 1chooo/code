"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/edit-distance/
Pattern: Dynamic Programming (2D DP)
Time: O(m * n), Space: O(min(m, n))
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Ensure word2 is the shorter string so DP rows use O(min(m, n)) space.
        if len(word1) < len(word2):
            word1, word2 = word2, word1

        m, n = len(word1), len(word2)
        # prev[j] = min edits to convert word1[:i - 1] to word2[:j].
        prev = list(range(n + 1))

        for i in range(1, m + 1):
            curr = [i] + [0] * n
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    # Characters already match; carry over diagonal subproblem.
                    curr[j] = prev[j - 1]
                else:
                    # 1 + min(delete from word1, insert into word1, replace)
                    curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
            prev = curr

        return prev[n]
