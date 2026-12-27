"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/word-ladder/
Pattern: Graphs (BFS + Wildcard Pattern Buckets)
Time: O(N * L^2), Space: O(N * L^2)
"""

from collections import defaultdict, deque
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        L = len(beginWord)
        # Bucket words by wildcard pattern, e.g. "hot" -> "*ot", "h*t", "ho*"
        buckets: defaultdict[str, List[str]] = defaultdict(list)
        for word in wordList:
            for i in range(L):
                buckets[word[:i] + "*" + word[i + 1:]].append(word)

        # BFS level by level: the first time we reach endWord is the shortest path
        queue = deque([(beginWord, 1)])
        visited = {beginWord}
        while queue:
            word, steps = queue.popleft()
            for i in range(L):
                pattern = word[:i] + "*" + word[i + 1:]
                for nxt in buckets[pattern]:
                    if nxt == endWord:
                        return steps + 1
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, steps + 1))
                # Clear the bucket so it is never scanned again
                buckets[pattern] = []
        return 0
