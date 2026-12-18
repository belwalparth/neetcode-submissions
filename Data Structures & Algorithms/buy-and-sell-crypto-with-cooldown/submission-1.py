class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        memo={}
        def profit(i,buying):
            if i>=n:
                return 0
            if (i,buying) in memo:
                return memo[(i,buying)]
            if buying:
                memo[(i,buying)]=max(profit(i+1,0)-prices[i],profit(i+1,1))
            else:
                memo[(i,buying)]=max(prices[i]+profit(i+2,1),profit(i+1,0))
            return memo[(i,buying)]
        return profit(0,1)