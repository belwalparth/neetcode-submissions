class Solution:
    df={}
    def climbStairs(self, n: int) -> int:
        
        if n<=1:
            return 1
        if n in self.df:
            return self.df[n]
        self.df[n]= self.climbStairs(n-1)+self.climbStairs(n-2)

        return self.df[n]