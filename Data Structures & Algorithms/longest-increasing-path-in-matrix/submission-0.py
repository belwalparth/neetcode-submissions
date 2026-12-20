from typing import List

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        dp = [[0] * m for _ in range(n)]
        
        def dfs(i: int, j: int, prev_val: int) -> int:
            if i < 0 or j < 0 or i >= n or j >= m or matrix[i][j] <= prev_val:
                return 0
            if dp[i][j] != 0:
                return dp[i][j]
            
            curr = matrix[i][j]
            dp[i][j] = 1 + max(
                dfs(i + 1, j, curr),
                dfs(i - 1, j, curr),
                dfs(i, j + 1, curr),
                dfs(i, j - 1, curr)
            )
            return dp[i][j]
        
        ans = 0
        for r in range(n):
            for c in range(m):
                ans = max(ans, dfs(r, c, -1))
        return ans
