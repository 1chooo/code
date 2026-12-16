"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/coin-change/
Pattern: Dynamic Programming (Unbounded Knapsack)
Time: O(amount * n), Space: O(amount)
"""
from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[a] = fewest coins needed to make amount a; amount + 1 acts as "infinity"
        INF = amount + 1
        dp = [0] + [INF] * amount

        for a in range(1, amount + 1):
            for coin in coins:
                # Transition from the smaller amount a - coin (each coin can be reused)
                if coin <= a and dp[a - coin] + 1 < dp[a]:
                    dp[a] = dp[a - coin] + 1

        # Still "infinity" means the amount is unreachable
        return dp[amount] if dp[amount] != INF else -1
