"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/redundant-connection/
Pattern: Graphs (Union-Find / Disjoint Set Union)
Time: O(N * α(N)), Space: O(N)
"""

from typing import List


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        # 1-indexed parent and component size arrays for Disjoint Set Union (DSU)
        parent = list(range(n + 1))
        size = [1] * (n + 1)

        def find(x: int) -> int:
            # Path halving: compress the path toward the root
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(u: int, v: int) -> bool:
            root_u, root_v = find(u), find(v)
            # Same root means u and v are already connected; this edge closes a cycle
            if root_u == root_v:
                return False

            # Union by size: attach the smaller tree under the larger tree's root
            if size[root_u] < size[root_v]:
                parent[root_u] = root_v
                size[root_v] += size[root_u]
            else:
                parent[root_v] = root_u
                size[root_u] += size[root_v]
            return True

        # Process edges in order; the first edge connecting two nodes in the same set is redundant
        for u, v in edges:
            if not union(u, v):
                return [u, v]

        return []
