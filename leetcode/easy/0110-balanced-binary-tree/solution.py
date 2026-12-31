# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        if root is None:
            return True
        def height(root):
            if root is None:
                return 0
            return 1+max(height(root.left),height(root.right))
        lefth=height(root.left)
        righth=height(root.right)
        if abs(lefth-righth)>1:
            return False 
        left=self.isBalanced(root.left)
        right=self.isBalanced(root.right)
        if not left or not right:
            return False
        return True