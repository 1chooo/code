"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-consecutive-sequence/
Pattern: Arrays & Hashing (Hash Set)
Time: O(n), Space: O(n)
"""

from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Store unique values for O(1) average lookup
        num_set = set(nums)
        longest = 0

        # Iterate over the set to avoid duplicate work on repeated values
        for num in num_set:
            # Only start counting when num is the beginning of a sequence
            if num - 1 not in num_set:
                length = 1
                while num + length in num_set:
                    length += 1
                if length > longest:
                    longest = length

        return longest
