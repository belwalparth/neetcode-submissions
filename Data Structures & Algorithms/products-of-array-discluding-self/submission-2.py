class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        preprod,postprod,res=[0]*n,[0]*n,[0]*n
        preprod[0]=postprod[n-1]=1
        for i in range(1,n):
            preprod[i]=nums[i-1]*preprod[i-1]
        for i in range(n-2,-1,-1):
            postprod[i]=nums[i+1]*postprod[i+1]
        for i in range(n):
            res[i]=preprod[i]*postprod[i]
        return res