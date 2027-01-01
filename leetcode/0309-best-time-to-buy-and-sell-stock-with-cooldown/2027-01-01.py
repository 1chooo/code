"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
Pattern: Dynamic Programming (State Machine: hold / sold / rest)
Time: O(n), Space: O(1)
"""

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # hold: max profit while holding a stock
        # sold: max profit on the day we just sold (next day is cooldown)
        # rest: max profit while not holding and free to buy
        hold, sold, rest = -prices[0], 0, 0

        for price in prices[1:]:
            prev_sold = sold
            sold = hold + price            # sell today
            hold = max(hold, rest - price)  # keep holding, or buy from rest (not from sold -> cooldown)
            rest = max(rest, prev_sold)     # stay idle, or cooldown after yesterday's sell

        # Ending while holding is never optimal
        return max(sold, rest)
