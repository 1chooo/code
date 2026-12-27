"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/word-search-ii/
Pattern: Trie + Backtracking (DFS)
Time: O(M * N * 4 * 3^(L-1)), Space: O(K) where K = total chars in words
"""

from typing import List, Optional


class TrieNode:
    __slots__ = ("children", "word")

    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.word: Optional[str] = None  # set at the node where a word ends


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # 1. Build a trie of all words so one DFS checks every word at once
        root = TrieNode()
        for w in words:
            node = root
            for ch in w:
                node = node.children.setdefault(ch, TrieNode())
            node.word = w

        rows, cols = len(board), len(board[0])
        res: List[str] = []

        def dfs(r: int, c: int, parent: TrieNode) -> None:
            ch = board[r][c]
            node = parent.children[ch]

            # 2. Found a word: record it once, then clear it to avoid duplicates
            if node.word is not None:
                res.append(node.word)
                node.word = None

            # 3. Mark visited in-place, explore 4 neighbors, then restore
            board[r][c] = "#"
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node.children:
                    dfs(nr, nc, node)
            board[r][c] = ch

            # 4. Prune exhausted trie branches so later searches skip them
            if not node.children and node.word is None:
                del parent.children[ch]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)
        return res
