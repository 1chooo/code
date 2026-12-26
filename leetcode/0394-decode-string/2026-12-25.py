"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/decode-string/
Pattern: Stack
Time: O(n + output_length), Space: O(n + output_length)
"""


class Solution:
    def decodeString(self, s: str) -> str:
        # Each stack frame stores (previous_string_chunks, repeat_count)
        stack: list[tuple[list[str], int]] = []
        cur_chars: list[str] = []
        cur_num = 0

        for ch in s:
            if ch.isdigit():
                # Build multi-digit repeat count
                cur_num = cur_num * 10 + int(ch)
            elif ch == "[":
                # Push current context and reset for the nested substring
                stack.append((cur_chars, cur_num))
                cur_chars = []
                cur_num = 0
            elif ch == "]":
                # Repeat the inner substring and append it to the parent frame
                prev_chars, repeat = stack.pop()
                prev_chars.append("".join(cur_chars) * repeat)
                cur_chars = prev_chars
            else:
                cur_chars.append(ch)

        return "".join(cur_chars)
