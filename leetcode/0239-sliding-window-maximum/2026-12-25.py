"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/sliding-window-maximum/
Pattern: Sliding Window (Monotonic Deque)
Time: O(n), Space: O(k)
"""

from collections import deque
from typing import Deque, List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if not nums or k <= 0:
            return []

        # Store indices in monotonically decreasing order of their values.
        window: Deque[int] = deque()
        result: List[int] = []

        for right, num in enumerate(nums):
            # Drop indices that have slid out of the left bound of the window.
            left = right - k + 1
            if window and window[0] < left:
                window.popleft()

            # Maintain decreasing order: smaller elements can never be the max
            # while `num` is still in the window.
            while window and nums[window[-1]] <= num:
                window.pop()

            window.append(right)

            # Once the first full window of size k is formed, record its max.
            if right >= k - 1:
                result.append(nums[window[0]])

        return result
