"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/gas-station/
Pattern: Greedy (Running Balance / Reset Start)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # If total gas < total cost, no start can work.
        total = 0
        # Fuel in the tank since the current candidate start.
        tank = 0
        start = 0

        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            total += diff
            tank += diff
            # Can't reach i + 1 from start, and no station in [start, i]
            # can either, so the next candidate is i + 1.
            if tank < 0:
                start = i + 1
                tank = 0

        # A solution is guaranteed unique when total >= 0.
        return start if total >= 0 else -1
