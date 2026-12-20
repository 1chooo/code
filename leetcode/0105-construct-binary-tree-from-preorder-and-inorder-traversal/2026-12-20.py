"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
Pattern: Trees (DFS / Divide & Conquer + Hash Map)
Time: O(n), Space: O(n)
"""

from typing import List, Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(
        self, preorder: List[int], inorder: List[int]
    ) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) root splits
        inorder_index = {val: idx for idx, val in enumerate(inorder)}
        pre_idx = 0

        def build(in_left: int, in_right: int) -> Optional[TreeNode]:
            nonlocal pre_idx
            if in_left > in_right:
                return None

            # Next value in preorder is always the current subtree's root
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(root_val)

            # Build left subtree before right to match preorder traversal order
            mid = inorder_index[root_val]
            root.left = build(in_left, mid - 1)
            root.right = build(mid + 1, in_right)
            return root

        return build(0, len(inorder) - 1)
