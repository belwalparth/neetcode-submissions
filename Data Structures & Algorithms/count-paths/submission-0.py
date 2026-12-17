class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        directions=[(0,1),(1,0)]
        memo=[[-1]*n for _ in range(m)]
        def dfs(i,j):
            if i==m-1 and j==n-1:
                return 1
            if memo[i][j]!=-1:
                return memo[i][j]
            memo[i][j]=0
            for dr,dc in directions:
                if i+dr<m and j+dc<n:
                    memo[i][j]+=dfs(i+dr,j+dc)
            return memo[i][j]
        return dfs(0,0)