class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        graph=[["."]*n for _ in range(n)]
        res=[]
        col,pos_diag,neg_diag=set(),set(),set()
        def backtrack(r):
            if r==n:
                copy=["".join(row) for row in graph]
                res.append(copy)
                return
            for c in range(n):
                if c in col or (r+c) in pos_diag or (r-c) in neg_diag:
                    continue
                col.add(c)
                pos_diag.add(r+c)
                neg_diag.add(r-c)
                graph[r][c]="Q"
                backtrack(r+1)
                col.remove(c)
                pos_diag.remove(r+c)
                neg_diag.remove(r-c)
                graph[r][c]="."
        backtrack(0)
        return res