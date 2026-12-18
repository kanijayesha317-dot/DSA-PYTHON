from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        ps = [0] * (n + 1)
        cs = [0] * (n + 1)

        for i in range(n):
            ps[i + 1] = ps[i] + nums[i]
            cs[i + 1] = cs[i] + cost[i]

        INF = 10**30
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            curr = [INF] * (n + 1)

            hull = []
            head = 0

            for j in range(t, n + 1):
                i = j - 1

                if prev[i] != INF:
                    m = -cs[i]
                    b = prev[i]

                    while len(hull) - head >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = ps[j] + k * t

                while len(hull) - head >= 2:
                    m1, b1 = hull[head]
                    m2, b2 = hull[head + 1]

                    if m2 * x + b2 <= m1 * x + b1:
                        head += 1
                    else:
                        break

                if len(hull) > head:
                    m, b = hull[head]
                    curr[j] = x * cs[j] + m * x + b

            ans = min(ans, curr[n])
            prev = curr

        return ans