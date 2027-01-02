class Solution:
    def heightOfBinaryTree(self, root):
        if root is None:
            return -1
        return 1+ max(self.heightOfBinaryTree(root.left),self.heightOfBinaryTree(root.right))