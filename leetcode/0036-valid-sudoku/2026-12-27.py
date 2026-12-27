"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/valid-sudoku/
Pattern: Arrays & Hashing (Hash Sets per Row / Column / Box)
Time: O(1) (fixed 9x9 board), Space: O(1)
"""

from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # One set per row, column, and 3x3 box
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                v = board[r][c]
                if v == ".":
                    continue
                # Box index: (r // 3) picks the band, (c // 3) picks the stack
                b = (r // 3) * 3 + c // 3
                if v in rows[r] or v in cols[c] or v in boxes[b]:
                    return False  # duplicate digit in a unit
                rows[r].add(v)
                cols[c].add(v)
                boxes[b].add(v)
        return True
