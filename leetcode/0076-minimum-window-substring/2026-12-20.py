"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/minimum-window-substring/
Pattern: Sliding Window + Hash Map
Time: O(m + n), Space: O(k)
"""

from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        need = Counter(t)
        window: dict[str, int] = {}
        required = len(need)
        formed = 0

        best_len = float("inf")
        best_start = 0
        left = 0

        for right, ch in enumerate(s):
            # Expand the window by including s[right]
            if ch in need:
                window[ch] = window.get(ch, 0) + 1
                if window[ch] == need[ch]:
                    formed += 1

            # Shrink from the left while the window still satisfies all requirements
            while formed == required:
                window_len = right - left + 1
                if window_len < best_len:
                    best_len = window_len
                    best_start = left

                left_ch = s[left]
                if left_ch in need:
                    if window[left_ch] == need[left_ch]:
                        formed -= 1
                    window[left_ch] -= 1
                left += 1

        return "" if best_len == float("inf") else s[best_start : best_start + int(best_len)]
