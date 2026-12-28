"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/unique-paths/
Pattern: Dynamic Programming (2D Grid DP, rolling 1D array)
Time: O(m * n), Space: O(n)
"""


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # row[j] = number of ways to reach cell (current_row, j)
        # First row: only one way to reach each cell (keep moving right)
        row = [1] * n

        for _ in range(1, m):
            for j in range(1, n):
                # ways from above (old row[j]) + ways from the left (new row[j - 1])
                row[j] += row[j - 1]

        return row[-1]
