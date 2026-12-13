class Solution:
    def numDecodings(self, s: str) -> int:
        df=[-1]*len(s)
        def dfs(i):
            if i==len(s):
                return 1
            if s[i]=='0':
                return 0
            if df[i]!=-1:
                return df[i]
            df[i]=dfs(i+1)
            if i<len(s)-1:
                if(s[i]=='1') or((s[i]=='2' and s[i+1]<'7')):
                    df[i]+=dfs(i+2)
            return df[i]
        return dfs(0)