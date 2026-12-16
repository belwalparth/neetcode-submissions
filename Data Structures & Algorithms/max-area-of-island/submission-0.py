class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area=0
        temp_area=0
        def dfs(r,c,res):
            if grid[r][c]==0:
                return res
            res+=1
            grid[r][c]=0
            for i in range(-1,2,1):
                if r+i>-1 and r+i<len(grid):
                    for j in range(-1,2,1):
                        if c+j>-1 and c+j<len(grid[0]) and i!=j and i!=-j:
                            res=dfs(r+i,c+j,res)
                            
            return res
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                
                area=max(area,dfs(i,j,0))
        return area