"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/implement-trie-prefix-tree/
Pattern: Trie
Time: O(L) per operation (L = word/prefix length), Space: O(total chars inserted)
"""


class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.is_end = False


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            # Create the child on demand, then descend
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True  # mark a complete word

    def _walk(self, s: str) -> TrieNode | None:
        # Follow s character by character; None if the path breaks
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end  # must end exactly at a word

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
