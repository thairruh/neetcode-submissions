# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        if not root:
            return 0

        depth = 1

        depthL = depth + self.maxDepth(root.left)
        depthR = depth + self.maxDepth(root.right)

        return max(depthL, depthR)