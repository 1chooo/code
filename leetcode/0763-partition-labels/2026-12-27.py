"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/partition-labels/
Pattern: Greedy (Last Occurrence + Interval Extension)
Time: O(n), Space: O(1) (at most 26 letters)
"""

from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # Last index where each character appears.
        last = {ch: i for i, ch in enumerate(s)}

        sizes: List[int] = []
        start = end = 0
        for i, ch in enumerate(s):
            # The current part must extend to cover every char seen so far.
            end = max(end, last[ch])
            # Once i reaches end, no char in s[start:i+1] appears later: cut here.
            if i == end:
                sizes.append(end - start + 1)
                start = i + 1

        return sizes
