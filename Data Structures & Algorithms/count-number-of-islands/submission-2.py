class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count=0
        def dfs(a,b):
            if grid[a][b]=="0":
                return False
            grid[a][b]="0"
            for i in range(-1,2,1):
                if a+i>-1 and a+i<len(grid):
                    for j in range(-1,2,1):
                        if b+j>-1 and b+j<len(grid[0]) and i!=j and i!=-j:
                            dfs(a+i,b+j)
            return True
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if dfs(i,j):
                    count+=1
        return count
                    