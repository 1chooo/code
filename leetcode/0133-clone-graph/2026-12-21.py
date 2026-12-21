"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/clone-graph/
Pattern: Graphs (DFS + Hash Map)
Time: O(V + E), Space: O(V)
"""

from typing import Dict, List, Optional


class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List["Node"]] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if node is None:
            return None

        # Map each original node to its cloned counterpart to handle cycles
        cloned: Dict[Node, Node] = {}

        def dfs(curr: Node) -> Node:
            if curr in cloned:
                return cloned[curr]

            # Register the clone before visiting neighbors to prevent infinite recursion
            copy = Node(curr.val)
            cloned[curr] = copy

            for neighbor in curr.neighbors:
                copy.neighbors.append(dfs(neighbor))

            return copy

        return dfs(node)
