class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        tmpmin = float("inf")

        for price in prices:
            tmpmin = min(tmpmin, price)
            profit = max(profit, price - tmpmin)

        return profit