"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/longest-increasing-path-in-a-matrix/
Pattern: Graphs (Topological Sort / Layer Peeling on DAG)
Time: O(m * n), Space: O(m * n)
"""
from collections import deque
from typing import List


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

        # Edge u -> v when matrix[v] > matrix[u]; strict increase makes it a DAG.
        # outdegree = number of strictly larger neighbors.
        outdegree = [[0] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                        outdegree[r][c] += 1

        # Start from local maxima (path ends) and peel layer by layer.
        queue = deque((r, c) for r in range(rows) for c in range(cols) if outdegree[r][c] == 0)
        layers = 0
        while queue:
            layers += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] < matrix[r][c]:
                        outdegree[nr][nc] -= 1
                        if outdegree[nr][nc] == 0:
                            queue.append((nr, nc))

        # Number of layers == length of the longest increasing path
        return layers
