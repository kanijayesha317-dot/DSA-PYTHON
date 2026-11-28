
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # Count items having each factor
        cnt = [0] * (n + 1)
        min_price = float('inf')

        for factor, price in items:
            cnt[factor] += 1
            min_price = min(min_price, price)

        # Calculate free-copy opportunities for each factor
        gain = [0] * (n + 1)

        for f in range(1, n + 1):
            total = 0
            for j in range(f, n + 1, f):
                total += cnt[j]

            gain[f] = total - 1

        # Collect profitable purchases
        deals = []

        for factor, price in items:
            if gain[factor] > 0 and price < 2 * min_price:
                deals.append((price, gain[factor]))

        # Buy cheaper double-value copies first
        deals.sort()

        ans = 0

        for price, count in deals:
            if budget < price:
                break

            take = min(count, budget // price)

            ans += take * 2
            budget -= take * price

        # Spend remaining budget on the cheapest item
        ans += budget // min_price

        return ans
