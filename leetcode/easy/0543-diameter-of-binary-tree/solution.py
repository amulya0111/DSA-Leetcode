# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def h(root):
#     if root is None:
#         return 0
#     return max(h(root.left),h(root.right))+1
class Solution(object):
    def diameterOfBinaryTree(self, root):
        maxi=[0]
        def h(root,maxi):
            if root is None:
                return 0
            lh=h(root.left,maxi)
            rh=h(root.right,maxi)
            maxi[0]=max(lh+rh,maxi[0])
            return max(h(lh,maxi),h(rh,maxi))+1
        h(root,maxi)
        return maxi[0]