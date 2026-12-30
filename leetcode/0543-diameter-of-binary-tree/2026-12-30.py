"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/diameter-of-binary-tree/
Pattern: Trees (DFS Post-order / Height + Global Max)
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
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0  # longest path (in edges) seen so far

        def height(node: Optional[TreeNode]) -> int:
            nonlocal best
            if node is None:
                return 0
            left = height(node.left)
            right = height(node.right)
            # Path passing through this node uses both subtrees.
            best = max(best, left + right)
            # Return height to the parent: only one branch can extend upward.
            return 1 + max(left, right)

        height(root)
        return best
