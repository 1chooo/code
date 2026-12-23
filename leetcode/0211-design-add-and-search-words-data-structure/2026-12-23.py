"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/design-add-and-search-words-data-structure/
Pattern: Trie + DFS (Backtracking)
Time: O(L) addWord; O(L) best / O(26^d * L) worst search, Space: O(N * L)
"""

from __future__ import annotations


class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}
        self.is_end: bool = False


class WordDictionary:
    def __init__(self) -> None:
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(index: int, node: TrieNode) -> bool:
            # Reached end of word; match only if this node marks a word ending
            if index == len(word):
                return node.is_end

            ch = word[index]
            if ch == ".":
                # Wildcard matches any existing child branch
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False

            if ch not in node.children:
                return False
            return dfs(index + 1, node.children[ch])

        return dfs(0, self.root)
