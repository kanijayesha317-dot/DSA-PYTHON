class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        from math import gcd

        def lcm(x, y):
            return x // gcd(x, y) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        left, right = 1, 2_000_000_000

        while left < right:
            mid = left + (right - left) // 2

            count = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // bc - mid // ac
                + mid // abc
            )

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left