"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/insert-delete-getrandom-o1/
Pattern: Design (Hash Map + Dynamic Array, Swap-with-Last Removal)
Time: O(1) average per operation, Space: O(n)
"""

import random
from typing import Dict, List


class RandomizedSet:
    def __init__(self) -> None:
        self.vals: List[int] = []  # values stored contiguously for O(1) random access
        self.index: Dict[int, int] = {}  # value -> its position in self.vals

    def insert(self, val: int) -> bool:
        if val in self.index:
            return False
        self.index[val] = len(self.vals)
        self.vals.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.index:
            return False
        # Move the last element into the removed slot, then pop the tail in O(1)
        i = self.index[val]
        last = self.vals[-1]
        self.vals[i] = last
        self.index[last] = i
        self.vals.pop()
        del self.index[val]  # delete after updating, so it also works when val is last
        return True

    def getRandom(self) -> int:
        return random.choice(self.vals)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
