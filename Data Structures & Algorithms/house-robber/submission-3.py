class Solution:
    def rob(self, nums: List[int]) -> int:
        df=[-1]*(len(nums)-1)
        def dfs(i):
            if i<0:
                return 0
            if df[i]!=-1:
                return df[i]
            df[i]=max(nums[i]+dfs(i-2),dfs(i-1))
            return df[i]
        return max(nums[len(nums)-1]+dfs(len(nums)-3), dfs(len(nums)-2))
