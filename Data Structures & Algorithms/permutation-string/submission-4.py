class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        ch1=list(s1)
        ch2=list(s2)
        map1={}
        map2={}
        l=0
        for ch in ch1:
            map1[ch]=map1.get(ch,0)+1
        for i,ch in enumerate(ch2):
            map2[ch]=map2.get(ch,0)+1
            if (i-l+1) > len(s1):
                map2[ch2[l]]=map2[ch2[l]]-1
                if not map2[ch2[l]]:
                    del map2[ch2[l]]
                l+=1
            if (i-l+1) == len(s1):
                if map1 == map2:
                    return True
        return False

        