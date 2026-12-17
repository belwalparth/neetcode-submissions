from collections import deque
class Solution:

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        def addCell(r,c):
            if(min(r,c)<0 or r==len(grid) or c==len(grid[0]) or ((r,c) in visited) or grid[r][c]==-1):
                return
            visited.add((r,c))
            queue.append([r,c])
        INF=2147483647
        queue=deque()
        visited=set()
        dist=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==0:
                    queue.append((i,j))
                    visited.add((i,j))
        dist=0
        while queue:
            for i in range(len(queue)):
                r,c=queue.popleft()
                grid[r][c]=dist
                addCell(r+1,c)
                addCell(r-1,c)
                addCell(r,c-1)
                addCell(r,c+1)
            dist+=1
        
                
                