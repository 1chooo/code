"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/group-anagrams/
Pattern: Arrays & Hashing
Time: O(N * K), Space: O(N * K)
"""

from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups: dict[tuple[int, ...], List[str]] = defaultdict(list)

        for s in strs:
            # Count frequency of each lowercase English letter ('a' to 'z')
            count = [0] * 26
            for ch in s:
                count[ord(ch) - ord("a")] += 1
            # Use the immutable tuple of counts as the hash key
            groups[tuple(count)].append(s)

        return list(groups.values())
