"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/course-schedule-ii/
Pattern: Graphs (Topological Sort / Kahn's Algorithm BFS)
Time: O(V + E), Space: O(V + E)
"""

from collections import deque
from typing import List


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Build adjacency list (prereq -> course) and in-degree counts.
        graph: List[List[int]] = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        # Start with all courses that have no prerequisites.
        queue = deque(c for c in range(numCourses) if indegree[c] == 0)
        order: List[int] = []

        while queue:
            node = queue.popleft()
            order.append(node)
            # "Take" this course: unlock neighbors whose in-degree drops to 0.
            for nxt in graph[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        # If a cycle exists, some courses never reach in-degree 0.
        return order if len(order) == numCourses else []
