"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/subarray-sum-equals-k/
Pattern: Arrays & Hashing (Prefix Sum + Hash Map)
Time: O(n), Space: O(n)
"""

from collections import defaultdict
from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Map each prefix sum to how many times it has occurred so far.
        # Seed with {0: 1} to account for subarrays starting at index 0.
        prefix_counts: dict[int, int] = defaultdict(int)
        prefix_counts[0] = 1

        prefix_sum = 0
        count = 0

        for num in nums:
            prefix_sum += num
            # Query BEFORE updating prefix_counts so k == 0 does not count empty subarrays.
            count += prefix_counts[prefix_sum - k]
            prefix_counts[prefix_sum] += 1

        return count
