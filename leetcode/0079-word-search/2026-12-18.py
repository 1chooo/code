"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/word-search/
Pattern: Backtracking / Grid DFS
Time: O(m * n * 3^L), Space: O(L)
"""

from collections import Counter
from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        if len(word) > rows * cols:
            return False

        # Early pruning: ensure the board has enough occurrences of each char
        board_counts = Counter(ch for row in board for ch in row)
        word_counts = Counter(word)
        if any(board_counts[ch] < cnt for ch, cnt in word_counts.items()):
            return False

        # Start from the rarer end to reduce branching factor
        if board_counts[word[0]] > board_counts[word[-1]]:
            word = word[::-1]

        def dfs(r: int, c: int, idx: int) -> bool:
            if idx == len(word):
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
                return False

            # Mark cell as visited in-place
            saved = board[r][c]
            board[r][c] = "#"

            found = (
                dfs(r + 1, c, idx + 1)
                or dfs(r - 1, c, idx + 1)
                or dfs(r, c + 1, idx + 1)
                or dfs(r, c - 1, idx + 1)
            )

            # Backtrack: restore original character
            board[r][c] = saved
            return found

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True

        return False
