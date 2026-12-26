# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter=0
        def bsf(node):
            if node==None:
                return 0
            lh=bsf(node.left)
            rh=bsf(node.right)
            self.diameter=max(self.diameter,lh+rh)
            return 1+max(lh,rh)
        bsf(root)
        return self.diameter

