class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        lowest = float("inf")
        highest = float("-inf")

        for p in prices:
            if p <= lowest:
                lowest = min(lowest, p)
                highest = p
            elif p >= highest:
                highest = max(highest, p)

            if lowest != float("inf") and highest != float("-inf"):
                profit = max(profit, highest - lowest)

        return profit