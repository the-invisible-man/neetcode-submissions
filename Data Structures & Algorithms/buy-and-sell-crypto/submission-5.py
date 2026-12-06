class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        lowest = float("inf")

        for p in prices:
            lowest = min(lowest, p)
            profit = max(profit, p - lowest)

        return profit
