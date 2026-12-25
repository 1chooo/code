"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/kth-smallest-element-in-a-bst/
Pattern: Trees (Iterative In-order Traversal / BST)
Time: O(H + k), Space: O(H) where H is the height of the tree
"""

from typing import Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Iterative in-order traversal visits BST nodes in ascending order
        # and lets us stop early as soon as we pop the k-th node.
        stack = []
        curr = root

        while curr or stack:
            # Push all left ancestors until reaching the smallest unvisited node.
            while curr:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()
            k -= 1
            if k == 0:
                return curr.val

            # Next smallest elements live in the right subtree of curr.
            curr = curr.right

        raise ValueError("k is out of bounds for the given BST")
