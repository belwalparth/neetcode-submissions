class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        c=set()
        l,r,res=0,0,0
        if len(s)<=1:
            return len(s)
        while l<=r and r<len(s):
            if (s[r] in c):
                c.remove(s[l])
                l+=1
                continue
            res=max(res,r-l+1)
            c.add(s[r])
            r+=1
        return res