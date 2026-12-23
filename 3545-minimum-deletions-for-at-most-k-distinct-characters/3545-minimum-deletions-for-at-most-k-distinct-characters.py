class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26

        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        counts = sorted(f for f in freq if f > 0)

        return sum(counts[:max(0, len(counts) - k)])