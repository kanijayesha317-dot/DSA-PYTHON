class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        left = [-1] * m
        right = [n] * m

        j = 0
        for i in range(m):
            while j < n and s[i] != t[j]:
                j += 1

            if j == n:
                break

            left[i] = j
            j += 1

        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        for i in range(m):
            prev = left[i - 1] if i > 0 else -1
            nxt = right[i + 1] if i < m - 1 else n

            if (i == 0 or prev != -1) and \
               (i == m - 1 or nxt != n) and \
               nxt - prev >= 2:
                return True

        return False