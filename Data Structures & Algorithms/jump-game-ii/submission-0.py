class Solution:
    def jump(self, nums: List[int]) -> int:
        farthest=0
        jump=0
        curr_dist=0
        for i in range(len(nums)):
            if curr_dist>=len(nums)-1:
                return jump
            farthest=max(farthest,i+nums[i])
            if i==curr_dist:
                jump+=1
                curr_dist=farthest
        return jump