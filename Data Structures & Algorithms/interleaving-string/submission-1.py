class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1)+len(s2)!=len(s3):
            return False
        dp={}
        def dfs(i,j,k):
            if k==len(s3):
                return (i==len(s1)) and (j==len(s2))
            if (i,j) in dp:
                return dp[(i,j)]
            res=False
            if i<len(s1) and s3[k]==s1[i]:
                if dfs(i+1,j,k+1):
                    res= True
            if not res and j<len(s2) and s2[j]==s3[k]:
                if dfs(i,j+1,k+1):
                    res= True
            dp[(i,j)]=res
            return dp[(i,j)]
        return dfs(0,0,0)