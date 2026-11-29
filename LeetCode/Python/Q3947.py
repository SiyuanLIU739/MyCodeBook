class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        F = max(factor for factor, _ in items)

        quota = [0] * (F + 1)

        for factor, _ in items:
            quota[factor] += 1

        for i in range(1, F + 1):
            if(quota[i] == 0):
                continue

            for j in range(i * 2, F + 1, i):
                quota[i] += quota[j]

        # stuffs = [avg price, quota]
        stuffs = []
        for factor, price in items:
            if(quota[factor] != 0):
                stuffs.append([price / 2.0, quota[factor] - 1])
            stuffs.append([price, budget])

        stuffs.sort(key = lambda x: x[0])

        remaining_budget = budget
        ans = 0
        for price, quota in stuffs:
            # limited stuff
            if(quota != budget):
                count = min(quota, remaining_budget // (price * 2))
                ans += count * 2
                remaining_budget -= count * price * 2
            else:
                count = remaining_budget // price
                remaining_budget -= count * price
                ans += count
                break

        return int(ans)