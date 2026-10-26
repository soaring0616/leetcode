# 121. Best Time to Buy and Sell Stock (Easy)
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Tags: Array, Dynamic Programming
# Status: local tests pass
# Approach:
#   maxProfit:    one pass; keep the lowest price so far and the best price - lowest
#   maxProfit_v2: prefix minimum and suffix maximum arrays; answer is max(maxs[i] - mins[i])
# Complexity: maxProfit O(n) time, O(1) space; maxProfit_v2 O(n) time, O(n) space
# Run: python3 0121-best-time-to-buy-and-sell-stock/solution.py

import json
from pathlib import Path


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy_price = 10001 # see limitayion
        profit = 0

        for i in range(len(prices)):
            buy_price = min(buy_price, prices[i])
            profit = max(profit, prices[i]-buy_price)

        return profit
    
    def maxProfit_v2(self, prices: list[int]) -> int:
        """
        :type prices: List[int]
        :rtype: int
        """

        if not prices: return 0
        N = len(prices)
        mins = [0]*N
        maxs = [0]*N
        mins[0] = prices[0]
        for i in range(1, N):
            mins[i] = min(mins[i-1], prices[i])
        maxs[N-1] = prices[N-1]

        for j in range(N-2, -1, -1):
            maxs[j] = max(maxs[j+1], prices[j])
        return max(maxs[i] - mins[i] for i in range(N))


if __name__ == '__main__':
    solution = Solution()

    # 31,915 prices (the old "TLE version" input), kept in a data file next to this one
    tle_case = json.loads((Path(__file__).parent / "tle_case.json").read_text())

    cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),  # falling prices: don't trade
        ([5], 0),              # a single day
        ([2, 4, 1], 2),        # the lowest price comes after the best sale
        ([3, 3, 3], 0),
        (tle_case, 999),
    ]
    for method in (solution.maxProfit, solution.maxProfit_v2):
        for prices, expected in cases:
            got = method(prices)
            assert got == expected, f"{method.__name__}({prices[:10]}): got {got}, expected {expected}"

    print("all tests passed")
