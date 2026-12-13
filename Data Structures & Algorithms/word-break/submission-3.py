class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo=[None]*len(s)
        def dfs(i):
            if i==len(s):
                return True
            if memo[i]!=None:
                return memo[i]
            for word in wordDict:
                if (( (i+len(word))<=len(s))and s[i:i+len(word)]==word):
                    if dfs(i+len(word)):
                        memo[i]=True
                        return True
            memo[i]=False
            return False
        return dfs(0)