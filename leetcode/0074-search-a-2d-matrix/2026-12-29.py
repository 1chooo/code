"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/search-a-2d-matrix/
Pattern: Binary Search (Flattened 2D Index)
Time: O(log(m * n)), Space: O(1)
"""
from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])

        # Treat the matrix as one sorted array of length m * n
        lo, hi = 0, m * n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            # Map the 1D index back to (row, col)
            val = matrix[mid // n][mid % n]
            if val == target:
                return True
            if val < target:
                lo = mid + 1
            else:
                hi = mid - 1

        return False
