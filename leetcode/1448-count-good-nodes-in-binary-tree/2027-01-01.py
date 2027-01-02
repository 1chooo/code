"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/count-good-nodes-in-binary-tree/
Pattern: Trees (DFS Carrying Path Max)
Time: O(n), Space: O(h)
"""

from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        # Each entry: (node, max value on the path from root to its parent)
        stack: list[tuple[Optional[TreeNode], int]] = [(root, root.val)]
        while stack:
            node, path_max = stack.pop()
            if node is None:
                continue
            # Good node: no ancestor has a larger value
            if node.val >= path_max:
                count += 1
            path_max = max(path_max, node.val)
            stack.append((node.left, path_max))
            stack.append((node.right, path_max))
        return count
