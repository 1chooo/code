"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/course-schedule/
Pattern: Graph / Topological Sort (Kahn's BFS)
Time: O(V + E), Space: O(V + E)
"""
from collections import deque
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build adjacency list (prereq -> dependent courses) and in-degrees
        graph: List[List[int]] = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        # Start from courses with no prerequisites
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        taken = 0

        while queue:
            node = queue.popleft()
            taken += 1
            # "Take" this course: remove its outgoing edges
            for nxt in graph[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        # A cycle leaves some courses with in-degree > 0 forever
        return taken == numCourses
