"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/combination-sum/
Pattern: Backtracking
Time: O(N^(T/M + 1)), Space: O(T/M)  # N = len(candidates), T = target, M = min(candidates)
"""
from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()  # sorted order lets us break early once a candidate is too big
        res: List[List[int]] = []
        path: List[int] = []

        def backtrack(start: int, remain: int) -> None:
            if remain == 0:
                res.append(path[:])  # copy, since path keeps mutating
                return
            for i in range(start, len(candidates)):
                c = candidates[i]
                if c > remain:
                    break  # all later candidates are even larger
                path.append(c)
                # Pass i (not i + 1): the same number may be reused,
                # but never go back to earlier indices -> no duplicate combinations
                backtrack(i, remain - c)
                path.pop()

        backtrack(0, target)
        return res
