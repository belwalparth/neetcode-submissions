class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        character=[0]*26
        for i in range(len(s)):
            character[ord(s[i])-97]+=1
            character[ord(t[i])-97]-=1
        return True if all(c==0 for c in character) else False