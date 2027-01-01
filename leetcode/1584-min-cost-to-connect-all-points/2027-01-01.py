"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/min-cost-to-connect-all-points/
Pattern: Graphs (Minimum Spanning Tree / Prim's on Dense Graph)
Time: O(n^2), Space: O(n)
"""

from typing import List


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        in_mst = [False] * n
        # dist[v] = cheapest edge connecting v to the current tree
        dist = [float("inf")] * n
        dist[0] = 0
        total = 0

        for _ in range(n):
            # Pick the closest point not yet in the tree (O(n) scan beats a heap on a complete graph)
            u = -1
            for v in range(n):
                if not in_mst[v] and (u == -1 or dist[v] < dist[u]):
                    u = v
            in_mst[u] = True
            total += dist[u]

            # Relax edges from the newly added point
            xu, yu = points[u]
            for v in range(n):
                if not in_mst[v]:
                    d = abs(xu - points[v][0]) + abs(yu - points[v][1])
                    if d < dist[v]:
                        dist[v] = d

        return int(total)
