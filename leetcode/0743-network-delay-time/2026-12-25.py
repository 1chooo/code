"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/network-delay-time/
Pattern: Graphs (Dijkstra's Algorithm / Min-Heap)
Time: O(E log V), Space: O(V + E)
"""

from collections import defaultdict
import heapq
from typing import Dict, List, Tuple


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Build directed weighted adjacency list: u -> [(v, weight), ...]
        graph: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        # Min-heap of (elapsed_time, node) starting from source k
        min_heap: List[Tuple[int, int]] = [(0, k)]
        shortest: Dict[int, int] = {}

        while min_heap:
            time, node = heapq.heappop(min_heap)
            # Skip stale entries once the shortest path to this node is finalized
            if node in shortest:
                continue
            shortest[node] = time

            # Early exit once all n nodes have received the signal
            if len(shortest) == n:
                return time

            for neighbor, weight in graph[node]:
                if neighbor not in shortest:
                    heapq.heappush(min_heap, (time + weight, neighbor))

        return -1
