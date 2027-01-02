# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None
class Solution:
    def isHeightBalanced(self, root):
        def isBalanced(root):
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
            left=isBalanced(root.left)
            right=isBalanced(root.right)
            if not left or not right:
                return False
            return True
        if isBalanced(root):
            print("YES")
        else:
            print("NO")