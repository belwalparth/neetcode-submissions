class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        df={}
        def dfs(amt):
            if amt==0:
                return 0
            if amt in df:
                return df[amt]
            res=1e9
            for coin in coins:
                if amt-coin>=0:
                    res=min(res,1+dfs(amt-coin))
                df[amt]=res
            return df[amt]
        mincoin=dfs(amount)
        return -1 if mincoin>=1e9 else mincoin