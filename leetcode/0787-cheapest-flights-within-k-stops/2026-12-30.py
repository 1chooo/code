"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/cheapest-flights-within-k-stops/
Pattern: Graphs (Bellman-Ford, k+1 Rounds)
Time: O(k * E), Space: O(n)
"""

from typing import List


class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        INF = float("inf")
        dist = [INF] * n
        dist[src] = 0

        # At most k stops == at most k + 1 edges, so relax k + 1 times.
        for _ in range(k + 1):
            # Relax from a snapshot so each round adds at most one edge.
            nxt = dist[:]
            for u, v, w in flights:
                if dist[u] != INF and dist[u] + w < nxt[v]:
                    nxt[v] = dist[u] + w
            dist = nxt

        return -1 if dist[dst] == INF else int(dist[dst])
