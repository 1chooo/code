"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/number-of-islands/
Pattern: Graph / DFS flood fill
Time: O(m * n), Space: O(m * n)
"""
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0

        def sink(r: int, c: int) -> None:
            # Iterative DFS (avoids Python recursion-depth limits on big grids)
            grid[r][c] = "0"
            stack = [(r, c)]
            while stack:
                cr, cc = stack.pop()
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                        grid[nr][nc] = "0"  # mark visited when pushing, not popping
                        stack.append((nr, nc))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    # Each unvisited land cell starts a new island
                    islands += 1
                    sink(r, c)

        return islands
