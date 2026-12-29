"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/binary-tree-level-order-traversal/
Pattern: Trees (BFS with Queue, Level by Level)
Time: O(n), Space: O(n)
"""

from collections import deque
from typing import List, Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        result: List[List[int]] = []
        queue = deque([root])

        while queue:
            # Snapshot the current level size before adding children.
            level: List[int] = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)

        return result
