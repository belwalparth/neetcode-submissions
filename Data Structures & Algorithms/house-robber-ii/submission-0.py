class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        memo = {}  # Cache using (i, flag) as the key
        
        def dfs(i, flag):
            if i < 0:
                return 0
            if i == 0:
                return nums[0] if flag else 0
            if (i, flag) in memo:
                return memo[(i, flag)]
                
            memo[(i, flag)] = max(nums[i] + dfs(i - 2, flag), dfs(i - 1, flag))
            return memo[(i, flag)]
            
        # Case 1: Exclude house 0 (flag=False), so we can consider up to the last house
        rob1 = dfs(len(nums) - 1, False)
        
        # Case 2: Allow house 0 (flag=True), so we must stop before the last house
        rob2 = dfs(len(nums) - 2, True)
        
        return max(rob1, rob2)
