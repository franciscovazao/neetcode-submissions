class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)<=1:
            return 0

        profit=0
        tmpmin=prices[0]
        #if (prices[1]-tmpmin)>profit:
        #    profit=(prices[1]-tmpmin)

        for i in range(1,len(prices)):
            if (prices[i]-tmpmin)>profit:
                profit=(prices[i]-tmpmin)
            if prices[i]<tmpmin:
                tmpmin=prices[i]

        return profit
