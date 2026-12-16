class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        area = 0

        def dfs(r, c):
            grid[r][c] = 0
            res = 1
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    res += dfs(nr, nc)
            return res

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    area = max(area, dfs(i, j))
        return area

