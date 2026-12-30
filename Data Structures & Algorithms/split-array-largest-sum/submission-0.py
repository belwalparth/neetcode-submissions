class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        n=len(nums)
        dp=[[-1]*(k+1) for _ in range(n)]
        inf=float("inf")
        def dfs(i,m):
            if i==n:
                return 0 if m==0 else inf
            if m==0:
                return inf
            if dp[i][m]!=-1:
                return dp[i][m]
            res=inf
            curSum=0
            for j in range(i,n-m+1):
                curSum+=nums[j]
                res=min(res,max(curSum,dfs(j+1,m-1)))
            dp[i][m]=res
            return res
        return dfs(0,k)
            