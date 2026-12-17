class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        visited=set()
        queue=deque()
        def addCell(i,j):
            if (min(i,j)<0 or i==len(grid) or j==len(grid[0]) or (i,j) in visited or grid[i][j]==0):
                return
            queue.append((i,j))
            visited.add((i,j))
            grid[i][j]=2

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    queue.append((i,j))
                    visited.add((i,j))
        mi=0
        while queue:
            for i in range(len(queue)):
                r,c=queue.popleft()
                visited.add((r,c))
                addCell(r+1,c)
                addCell(r-1,c)
                addCell(r,c+1)
                addCell(r,c-1)
            if queue:
                mi+=1
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    return -1
        return mi
        