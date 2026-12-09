# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        left_length=1+ self.maxDepth(root.left)
        right_length=1+ self.maxDepth(root.right)
        return left_length if ( left_length > right_length)  else right_length