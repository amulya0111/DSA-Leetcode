# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxPathSum(self, root):
        """
        important: remember to not take maxi as int, as it is immutable in functions
        """
        maxi=[float('-inf')]
        def height(root,maxi):
            if root is None:
                return 0
            l=max(0,height(root.left,maxi))
            r=max(0,height(root.right,maxi))
            maxi[0]=max(l+r+root.val,maxi[0])
            return max(l,r)+root.val
        height(root,maxi)
        return maxi[0]