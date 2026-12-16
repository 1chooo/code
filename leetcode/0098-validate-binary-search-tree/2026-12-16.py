"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/validate-binary-search-tree/
Pattern: Trees (Iterative In-order Traversal)
Time: O(n), Space: O(h)
"""

from typing import List, Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack: List[TreeNode] = []
        prev: Optional[int] = None
        node = root
        while stack or node:
            # Go as far left as possible
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            # In-order of a valid BST must be strictly increasing
            if prev is not None and node.val <= prev:
                return False
            prev = node.val
            node = node.right
        return True
