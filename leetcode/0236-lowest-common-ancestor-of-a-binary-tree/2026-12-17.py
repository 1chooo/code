"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
Pattern: Trees (DFS / Post-order Recursion)
Time: O(n), Space: O(h)
"""

from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x: int):
        self.val = x
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


class Solution:
    def lowestCommonAncestor(
        self,
        root: Optional["TreeNode"],
        p: "TreeNode",
        q: "TreeNode",
    ) -> Optional["TreeNode"]:
        # Base case: empty subtree, or current node is p or q itself.
        if root is None or root is p or root is q:
            return root

        # Search for p and q in the left and right subtrees.
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # If p and q are found in different subtrees, root is their LCA.
        if left is not None and right is not None:
            return root

        # Otherwise, propagate the non-None match (either the LCA or one of p/q).
        return left if left is not None else right
