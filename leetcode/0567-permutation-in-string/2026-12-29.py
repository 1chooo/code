"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/permutation-in-string/
Pattern: Sliding Window (Fixed Size + Frequency Matches)
Time: O(n), Space: O(1)
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        need = [0] * 26
        window = [0] * 26
        # Build counts for s1 and the first window of s2
        for i in range(n1):
            need[ord(s1[i]) - 97] += 1
            window[ord(s2[i]) - 97] += 1

        # matches = number of letters whose counts agree
        matches = sum(need[c] == window[c] for c in range(26))

        for r in range(n1, n2):
            if matches == 26:
                return True

            # Slide right: add s2[r]
            i = ord(s2[r]) - 97
            window[i] += 1
            if window[i] == need[i]:
                matches += 1
            elif window[i] == need[i] + 1:
                matches -= 1

            # Slide left: drop s2[r - n1]
            j = ord(s2[r - n1]) - 97
            window[j] -= 1
            if window[j] == need[j]:
                matches += 1
            elif window[j] == need[j] - 1:
                matches -= 1

        return matches == 26
