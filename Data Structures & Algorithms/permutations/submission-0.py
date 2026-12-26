class Solution:
    def permute(self, nums):

        result = []
        path = []

        # used[i] indicates whether nums[i]
        # is already included in the current path.
        used = [False] * len(nums)

        def backtrack():

            # A permutation is complete when every
            # element has been selected exactly once.
            if len(path) == len(nums):
                result.append(path.copy())
                return

            # Consider ALL indices at every level.
            for i in range(len(nums)):

                # Do not reuse an element already
                # present in the current permutation.
                if used[i]:
                    continue

                # CHOOSE:
                # Mark the element as used and select it.
                used[i] = True
                path.append(nums[i])

                # EXPLORE:
                # Fill the next position.
                backtrack()

                # UNDO:
                # Remove the element and make it
                # available for other permutations.
                path.pop()
                used[i] = False

        backtrack()

        return result
        