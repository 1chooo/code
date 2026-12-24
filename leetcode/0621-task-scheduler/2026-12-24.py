"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/task-scheduler/
Pattern: Heap / Greedy (Math)
Time: O(N), Space: O(1)
"""

from collections import Counter
from typing import List


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Count frequency of each task (at most 26 uppercase English letters)
        counts = Counter(tasks)
        max_freq = max(counts.values())
        # Count how many distinct tasks share the maximum frequency
        max_count = sum(1 for freq in counts.values() if freq == max_freq)

        # Build (max_freq - 1) full frames of size (n + 1), plus the final row of max_count tasks
        min_intervals = (max_freq - 1) * (n + 1) + max_count

        # If remaining tasks fill all idle slots (or exceed them), no idle time is needed
        return max(len(tasks), min_intervals)
