class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        path,res=[],[]
        n=len(nums)
        def backtrack(i):
            if i==n:
                res.append(path.copy())
                return
            path.append(nums[i])
            backtrack(i+1)
            path.pop()
            backtrack(i+1)
        backtrack(0)
        return res