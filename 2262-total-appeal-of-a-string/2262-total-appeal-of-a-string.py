class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        current = 0
        result = 0

        for i, ch in enumerate(s):
            c = ord(ch) - ord('a')

            current += i - last[c]
            result += current

            last[c] = i

        return result