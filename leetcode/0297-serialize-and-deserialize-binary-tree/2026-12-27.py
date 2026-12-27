"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
Pattern: Trees (BFS Level-Order with Null Markers)
Time: O(n), Space: O(n)
"""

from collections import deque
from typing import Optional


# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encodes a tree to a single string."""
        if root is None:
            return ""

        out: list[str] = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node is None:
                # Null marker keeps the tree shape unambiguous.
                out.append("#")
                continue
            out.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)

        return ",".join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded data to tree."""
        if not data:
            return None

        vals = data.split(",")
        root = TreeNode(int(vals[0]))
        queue = deque([root])
        i = 1

        # Every non-null node wrote exactly two child tokens (left, right),
        # so we consume them in the same BFS order we produced them.
        while queue:
            node = queue.popleft()

            if vals[i] != "#":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)
            i += 1

            if vals[i] != "#":
                node.right = TreeNode(int(vals[i]))
                queue.append(node.right)
            i += 1

        return root


# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))
