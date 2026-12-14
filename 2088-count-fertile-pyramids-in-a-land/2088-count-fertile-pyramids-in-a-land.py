class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(direction):
            prev = [0] * n
            total = 0

            rows = range(m - 1, -1, -1) if direction == 1 else range(m)

            for i in rows:
                curr = [0] * n

                for j in range(n):
                    if grid[i][j] == 1:
                        left = prev[j - 1] if j > 0 else 0
                        middle = prev[j]
                        right = prev[j + 1] if j < n - 1 else 0

                        curr[j] = 1 + min(left, middle, right)
                        total += curr[j] - 1

                prev = curr

            return total

        return count(1) + count(-1)