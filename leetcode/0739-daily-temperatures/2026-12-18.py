"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/daily-temperatures/
Pattern: Monotonic Stack
Time: O(n), Space: O(n)
"""

from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        # Monotonic decreasing stack storing indices waiting for a warmer day.
        stack: List[int] = []

        for i, temp in enumerate(temperatures):
            # Strictly warmer day resolves all colder days on top of the stack.
            while stack and temperatures[stack[-1]] < temp:
                prev_idx = stack.pop()
                ans[prev_idx] = i - prev_idx
            stack.append(i)

        return ans
