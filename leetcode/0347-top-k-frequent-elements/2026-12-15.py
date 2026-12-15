"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/top-k-frequent-elements/
Pattern: Arrays & Hashing (Bucket Sort)
Time: O(n), Space: O(n)
"""

from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Count frequency of each number
        count = Counter(nums)

        # buckets[f] holds numbers that appear exactly f times (f <= n)
        buckets: List[List[int]] = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        # Walk from highest frequency down until we collect k numbers
        res: List[int] = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:
                    return res
        return res
