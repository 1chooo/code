"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/binary-tree-maximum-path-sum/
Pattern: Trees (DFS / Post-order)
Time: O(n), Space: O(h)
"""

from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Initialize with -inf so trees containing all negative values work properly.
        best = float("-inf")

        def max_gain(node: Optional[TreeNode]) -> int:
            nonlocal best
            if not node:
                return 0

            # Ignore negative child gains since taking them would only lower the sum.
            left_gain = max(max_gain(node.left), 0)
            right_gain = max(max_gain(node.right), 0)

            # Best path that splits at this node (uses both left and right branches).
            best = max(best, node.val + left_gain + right_gain)

            # Return the best single-branch gain upward to the parent.
            return node.val + max(left_gain, right_gain)

        max_gain(root)
        return int(best)
