class Solution:
    def findDuplicate(self, nums: list[int]) -> int:

        slow = fast = 0

        # Phase 1: Find meeting point
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # Phase 2: Find cycle entrance
        slow = 0

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow