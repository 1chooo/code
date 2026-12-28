"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/rotate-image/
Pattern: Matrix (Transpose + Reverse Rows)
Time: O(n^2), Space: O(1)
"""


class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        # 1) Transpose: swap across the main diagonal (only upper triangle)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # 2) Reverse each row -> 90 degrees clockwise
        for row in matrix:
            row.reverse()
