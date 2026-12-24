"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/time-based-key-value-store/
Pattern: Binary Search / Design
Time: O(1) set, O(log n) get, Space: O(m)
"""

from collections import defaultdict


class TimeMap:
    def __init__(self) -> None:
        # Map each key to a list of (timestamp, value) pairs.
        # Timestamps for set() are strictly increasing, so each list stays sorted.
        self.store: dict[str, list[tuple[int, str]]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        entries = self.store[key]
        left, right = 0, len(entries) - 1
        result = ""

        # Binary search for the rightmost entry with ts <= timestamp.
        while left <= right:
            mid = (left + right) // 2
            if entries[mid][0] <= timestamp:
                result = entries[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return result
