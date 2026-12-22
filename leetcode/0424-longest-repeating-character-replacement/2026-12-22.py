"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-repeating-character-replacement/
Pattern: Sliding Window + Hash Map
Time: O(n), Space: O(1)
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts: dict[str, int] = {}
        left = 0
        max_freq = 0
        best = 0

        for right, ch in enumerate(s):
            counts[ch] = counts.get(ch, 0) + 1
            # Track the highest single-char frequency seen in a window so far
            if counts[ch] > max_freq:
                max_freq = counts[ch]

            # If chars to replace exceed k, shrink the window from the left.
            # No need to recompute max_freq downward: a smaller max_freq
            # cannot beat the best window length already found.
            while (right - left + 1) - max_freq > k:
                counts[s[left]] -= 1
                left += 1

            window_len = right - left + 1
            if window_len > best:
                best = window_len

        return best
