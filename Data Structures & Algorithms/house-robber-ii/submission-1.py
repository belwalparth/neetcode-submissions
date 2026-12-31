class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        memo = {}

        def dfs(i, flag):
            # flag=True → last house available (limit = n)
            # flag=False → last house excluded (limit = n-1)
            limit = len(nums) if flag else len(nums) - 1
            if i >= limit:
                return 0
            if (i, flag) in memo:
                return memo[(i, flag)]
            memo[(i, flag)] = max(nums[i] + dfs(i + 2, flag), dfs(i + 1, flag))
            return memo[(i, flag)]

        return max(dfs(1, True), dfs(0, False))   