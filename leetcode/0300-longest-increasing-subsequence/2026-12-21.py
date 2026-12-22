"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-increasing-subsequence/
Pattern: Dynamic Programming / Binary Search (Patience Sorting)
Time: O(n log n), Space: O(n)
"""

from bisect import bisect_left
from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # tails[i] stores the smallest possible tail value of an increasing
        # subsequence of length i + 1 found so far.
        tails: List[int] = []

        for num in nums:
            # Find the leftmost position where num can replace an existing tail
            # (strictly increasing, so use bisect_left).
            idx = bisect_left(tails, num)
            if idx == len(tails):
                tails.append(num)
            else:
                tails[idx] = num

        return len(tails)
