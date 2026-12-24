# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def dfs(node):
            if node==None:
                return 0
            lh=dfs(node.left)
            rh=dfs(node.right)
            return 1+max(lh,rh)
        return dfs(root)
