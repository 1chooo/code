"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/coin-change-ii/
Pattern: Dynamic Programming (Unbounded Knapsack, Count Combinations)
Time: O(n * amount), Space: O(amount)
"""
from typing import List


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[a] = number of combinations that make up amount a
        dp = [0] * (amount + 1)
        dp[0] = 1  # one way to make 0: pick nothing

        # Outer loop over coins -> each combination counted once
        # (swapping loops would count permutations instead).
        for coin in coins:
            # Ascending a -> the same coin can be reused (unbounded).
            for a in range(coin, amount + 1):
                dp[a] += dp[a - coin]

        return dp[amount]
