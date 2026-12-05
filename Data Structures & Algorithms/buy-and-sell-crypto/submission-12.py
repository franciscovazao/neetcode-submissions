class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        tmpmin = prices[0]

        for price in prices:
            profit = max(profit, price - tmpmin)
            tmpmin = min(tmpmin, price)

        return profit