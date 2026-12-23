"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/binary-tree-right-side-view/
Pattern: Trees (BFS / Level-Order Traversal)
Time: O(n), Space: O(w) where w is the max width of the tree (O(n) worst case)
"""

from collections import deque
from typing import List, Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional["TreeNode"]) -> List[int]:
        if not root:
            return []

        result: List[int] = []
        queue: deque["TreeNode"] = deque([root])

        while queue:
            level_size = len(queue)
            for i in range(level_size):
                node = queue.popleft()
                # The last node popped in each level is the rightmost visible node
                if i == level_size - 1:
                    result.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return result
