"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/car-fleet/
Pattern: Sorting + Monotonic Stack (Arrival Times)
Time: O(n log n), Space: O(n)
"""

from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Process cars from closest to the target to farthest.
        cars = sorted(zip(position, speed), reverse=True)

        fleets = 0
        slowest = 0.0  # arrival time of the fleet directly ahead
        for pos, spd in cars:
            arrival = (target - pos) / spd
            # A car that would arrive later than the fleet ahead can't catch
            # it, so it leads a new fleet; otherwise it merges and is capped.
            if arrival > slowest:
                fleets += 1
                slowest = arrival

        return fleets
