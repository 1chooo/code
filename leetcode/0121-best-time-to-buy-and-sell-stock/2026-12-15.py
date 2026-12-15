"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Pattern: Sliding Window / Greedy (running minimum)
Time: O(n), Space: O(1)
"""
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]  # lowest price seen so far (best day to buy)
        best = 0  # max profit; stays 0 if no profitable trade exists

        for price in prices[1:]:
            if price < min_price:
                # Found a cheaper day to buy
                min_price = price
            else:
                # Sell today, having bought at the lowest earlier price
                best = max(best, price - min_price)

        return best
