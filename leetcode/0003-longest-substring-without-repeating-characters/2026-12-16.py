"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-substring-without-repeating-characters/
Pattern: Sliding Window + Hash Map
Time: O(n), Space: O(min(n, k))  # k = charset size
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: dict[str, int] = {}  # char -> latest index
        left = 0
        best = 0

        for right, ch in enumerate(s):
            # If ch is inside the current window, jump left past its last occurrence
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            last_seen[ch] = right
            best = max(best, right - left + 1)

        return best
